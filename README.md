# Spotify to YouTube Playlist Sync

> **Status: Archived and no longer maintained.** This repository is kept for reference. Changes to Spotify, YouTube, or their APIs may prevent the script from working.

This Python script reads tracks from a Spotify playlist, searches YouTube for each track, and adds the first search result to a selected YouTube playlist. It does not copy audio files.

## Important behavior

- The script modifies a real YouTube playlist without asking you to confirm each search result. Use a test playlist and verify the matches.
- It processes up to 50 Spotify playlist items per run and stores a numeric offset in `progress.json`.
- The saved offset is not associated with a playlist ID. Reusing the progress file with another playlist can skip tracks.
- The offset advances after an attempt, even if no YouTube result was added.

## Requirements

- Python 3.8 or newer
- A Spotify Developer app
- A Google Cloud project with YouTube Data API v3 enabled
- OAuth 2.0 client credentials for YouTube

## Setup

Clone the repository and enter its directory:

```bash
git clone https://github.com/Helvior-dev/Spotify-To-YouTube.git
cd Spotify-To-YouTube
```

Create and activate a virtual environment, then install dependencies:

- Windows PowerShell:

  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  pip install -r requirements.txt
  ```

- Linux or macOS:

  ```bash
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  ```

## Configure credentials

1. Create a Spotify app and register the redirect URI `http://localhost:8888/callback`.
2. Enable YouTube Data API v3 in Google Cloud and create an OAuth client for a desktop application. Save its JSON file in the project folder, or set `YOUTUBE_CREDENTIALS_FILE` to its path.
3. Copy `.env.example` to `.env` and set `SPOTIFY_CLIENT_ID` and `SPOTIFY_CLIENT_SECRET`. Playlist IDs are optional because the script prompts for them when they are blank.

Keep `.env`, the YouTube credentials JSON, `token_youtube.pkl`, and `progress.json` private. The default credential filename and local state files are ignored by Git. If you use a custom credentials filename, add it to `.gitignore` before committing.

## Run

```bash
python main.py
```

The first run opens browser-based authorization. The YouTube OAuth token and progress offset are stored locally for later runs.
