import os
import google.oauth2.credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# ================== CREDENCIALES ==================
SCOPES = ['https://www.googleapis.com/auth/youtube.upload']
TOKEN_FILE = 'token.json'
CLIENT_SECRET_FILE = 'client_secret.json'
# ==================================================

def get_authenticated_service():
    """
    Autentica con OAuth 2.0.
    - Si existe token.json válido, lo reusa.
    - Si no, abre el navegador para autorizar y guarda el token.
    """
    creds = None

    if os.path.exists(TOKEN_FILE):
        creds = google.oauth2.credentials.Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("🔄 Token expirado. Refrescando...")
            creds.refresh(Request())
        else:
            print("\n🌐 Abriendo navegador para autorizar tu cuenta de Google...")
            print("   Inicia sesión con: morenazo7676@gmail.com")
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
            creds = flow.run_local_server(port=0)

        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())
        print(f"✅ Token guardado en {TOKEN_FILE}")

    return build('youtube', 'v3', credentials=creds)


def upload_video(youtube, file_path, title, description):
    """Sube el video a YouTube."""
    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": description,
                "categoryId": "22",
                "tags": ["reddit", "stories", "python", "youtube"]
            },
            "status": {
                "privacyStatus": "private"
            }
        },
        media_body=MediaFileUpload(file_path, chunksize=-1, resumable=True)
    )

    print("\n⬆️  Subiendo video a YouTube...")
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"   Progreso: {int(status.progress() * 100)}%")

    print("-" * 50)
    print("✅ ¡Video subido exitosamente!")
    print(f"   ID:    {response.get('id')}")
    print(f"   URL:   https://www.youtube.com/watch?v={response.get('id')}")
    print("-" * 50)


if __name__ == "__main__":
    print("=" * 50)
    print("  YouTube Uploader - Canal: Reddit Stories")
    print("  Cuenta: morenazo7676@gmail.com")
    print("=" * 50)

    video_path = input("\n▶️  Ruta del archivo de video: ").strip().strip('"')
    title = input("▶️  Título del video: ").strip()
    description = input("▶️  Descripción: ").strip()

    if not os.path.exists(video_path):
        print(f"\n❌ Error: No se encontró el archivo: {video_path}")
    else:
        try:
            youtube = get_authenticated_service()
            upload_video(youtube, video_path, title, description)
        except Exception as e:
            print(f"\n🚨 Error: {e}")