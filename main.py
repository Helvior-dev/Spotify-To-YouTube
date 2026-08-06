import os
import json
import pickle
from pathlib import Path
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import google.auth.exceptions
from google.auth.transport.requests import Request

# Load environment variables
load_dotenv()

SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID", "")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET", "")
SPOTIFY_REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI", "http://localhost:8888/callback")
SPOTIFY_SCOPE = "playlist-read-private"

YOUTUBE_SCOPES = ["https://www.googleapis.com/auth/youtube"]
CREDENTIALS_FILE = os.getenv("YOUTUBE_CREDENTIALS_FILE", "credentials.json")
TOKEN_FILE = "token_youtube.pkl"
PROGRESS_FILE = "progress.json"


def authenticate_spotify():
    if not SPOTIFY_CLIENT_ID or not SPOTIFY_CLIENT_SECRET:
        raise ValueError(
            "Spotify Client ID or Client Secret missing. Please set them in your .env file."
        )
    return spotipy.Spotify(
        auth_manager=SpotifyOAuth(
            client_id=SPOTIFY_CLIENT_ID,
            client_secret=SPOTIFY_CLIENT_SECRET,
            redirect_uri=SPOTIFY_REDIRECT_URI,
            scope=SPOTIFY_SCOPE,
        )
    )


def authenticate_youtube():
    creds = None
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "rb") as token:
            try:
                creds = pickle.load(token)
            except Exception:
                creds = None

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
                with open(TOKEN_FILE, "wb") as token:
                    pickle.dump(creds, token)
            except google.auth.exceptions.RefreshError:
                creds = None

        if not creds:
            if not os.path.exists(CREDENTIALS_FILE):
                raise FileNotFoundError(
                    f"YouTube credentials file '{CREDENTIALS_FILE}' not found. "
                    "Download credentials.json from Google Cloud Console."
                )
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, YOUTUBE_SCOPES
            )
            creds = flow.run_local_server(port=0)
            with open(TOKEN_FILE, "wb") as token:
                pickle.dump(creds, token)

    return build("youtube", "v3", credentials=creds)


def get_spotify_tracks(sp, playlist_id, offset=0, limit=50):
    results = sp.playlist_items(
        playlist_id, offset=offset, limit=limit, fields="items(track(name,artists(name)))"
    )
    tracks = []
    for item in results.get("items", []):
        track = item.get("track")
        if track:
            track_name = track.get("name")
            artists = track.get("artists", [])
            if artists:
                artist_names = ", ".join([a["name"] for a in artists])
                tracks.append(f"{track_name} {artist_names}")
            else:
                tracks.append(track_name)
    return tracks


def add_to_youtube_playlist(youtube, playlist_id, song_query):
    request = youtube.search().list(part="snippet", q=song_query, maxResults=1)
    response = request.execute()

    items = response.get("items", [])
    if items:
        video_item = items[0]
        video_id = video_item.get("id", {}).get("videoId")
        if video_id:
            youtube.playlistItems().insert(
                part="snippet",
                body={
                    "snippet": {
                        "playlistId": playlist_id,
                        "resourceId": {"kind": "youtube#video", "videoId": video_id},
                    }
                },
            ).execute()
            print(f"  ✅ Added: {song_query}")
            return True
        else:
            print(f"  ⚠️ Video ID missing for query '{song_query}'.")
    else:
        print(f"  ⚠️ No search results found for '{song_query}'.")
    return False


def main():
    print("=" * 60)
    print(" 🎵 Spotify to YouTube Playlist Synchronizer")
    print("=" * 60)

    spotify_playlist_id = os.getenv("SPOTIFY_PLAYLIST_ID")
    if not spotify_playlist_id:
        spotify_playlist_id = input("Enter Spotify Playlist ID: ").strip()

    youtube_playlist_id = os.getenv("YOUTUBE_PLAYLIST_ID")
    if not youtube_playlist_id:
        youtube_playlist_id = input("Enter YouTube Playlist ID: ").strip()

    if not spotify_playlist_id or not youtube_playlist_id:
        print("❌ Playlist IDs are required.")
        return

    try:
        print("\n🔑 Authenticating services...")
        sp = authenticate_spotify()
        youtube = authenticate_youtube()
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return

    offset = 0
    if os.path.exists(PROGRESS_FILE):
        try:
            with open(PROGRESS_FILE, "r") as f:
                progress = json.load(f)
                offset = progress.get("offset", 0)
        except Exception:
            progress = {"offset": 0}
    else:
        progress = {"offset": 0}

    print(f"\n🚀 Starting sync from track #{offset + 1}...")

    limit = 50
    try:
        tracks = get_spotify_tracks(sp, spotify_playlist_id, offset=offset, limit=limit)
    except Exception as e:
        print(f"❌ Failed to fetch Spotify tracks: {e}")
        return

    if not tracks:
        print("✅ No more tracks left to process.")
        return

    for track in tracks:
        print(f"\nProcessing [{offset + 1}]: {track}")
        try:
            add_to_youtube_playlist(youtube, youtube_playlist_id, track)
        except Exception as e:
            print(f"  ❌ Failed to add to YouTube: {e}")

        offset += 1
        progress["offset"] = offset
        with open(PROGRESS_FILE, "w") as f:
            json.dump(progress, f)

        if offset % 50 == 0:
            print("\n⚠️ Batch limit of 50 reached for this run. Run script again to resume.")
            break

    print("\n✅ Session completed!")


if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
