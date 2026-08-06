# Spotify to YouTube Sync 🎵▶️

A Python utility to automatically transfer tracks from a Spotify playlist to a YouTube / YouTube Music playlist.

## 🚀 Features
- **Spotify Web API Integration**: Extracts track names and artist details from Spotify playlists via `spotipy`.
- **YouTube Data API v3**: Searches for matching videos on YouTube and inserts them into a target YouTube playlist.
- **Progress Preservation**: Maintains a local `progress.json` tracker to allow resuming transfers across sessions without creating duplicates.
- **Secure Configuration**: Uses environment variables (`.env`) for Client IDs, Secrets, and API paths to prevent secret leaks.

## 🛠️ Prerequisites

1. **Spotify Developer Application**:
   - Create an app on [Spotify Developer Dashboard](https://developer.spotify.com/dashboard).
   - Set Redirect URI to `http://localhost:8888/callback`.
2. **Google Cloud Platform Project**:
   - Enable **YouTube Data API v3** in Google Cloud Console.
   - Configure OAuth 2.0 Client ID and download the JSON file as `credentials.json`.

## 🛠️ Installation & Setup

1. **Navigate to project directory**:
   ```bash
   cd "Spotify to YouTube"
   ```

2. **Create & activate virtual environment**:
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - **Linux / macOS**:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Fill in your `SPOTIFY_CLIENT_ID` and `SPOTIFY_CLIENT_SECRET`.

5. **Run**:
   ```bash
   python main.py
   ```
