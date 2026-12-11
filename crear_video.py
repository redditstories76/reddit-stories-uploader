import subprocess
import os
import sys

FFMPEG_PATH = r"C:\Users\NMMI\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
OUTPUT_FILE = "video.mp4"

def crear_video(texto):
    """
    Genera un Short vertical (720x1280) de 30 segundos.
    - Fondo de color (degradado azul/verde)
    - Texto grande animado al centro
    - Recibe el texto por parámetro
    """
    vf = (
        "color=c=blue:s=720x1280:d=30,"
        "format=yuva420p,"
        f"drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='{texto}':"
        f"fontcolor=white:fontsize=90:"
        f"x=(w-text_w)/2:"
        f"y=(h-text_h)/2 + 50*sin(t):"
        f"shadowcolor=black:shadowx=2:shadowy=2,"
        f"drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='Dato curioso':"
        f"fontcolor=yellow:fontsize=40:"
        f"x=(w-text_w)/2:"
        f"y=h-150"
    )

    cmd = [
        FFMPEG_PATH,
        "-f", "lavfi",
        "-i", "color=c=black:s=720x1280:d=30",
        "-filter_complex", vf,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-r", "30",
        "-t", "30",
        "-y",
        OUTPUT_FILE
    ]

    print(f"Ejecutando ffmpeg para crear el video de 30 segundos...")
    print(f"Texto: {texto}\n")

    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(result.stderr)

        if os.path.exists(OUTPUT_FILE):
            size = os.path.getsize(OUTPUT_FILE)
            print(f"\n✅ ÉXITO: {OUTPUT_FILE} se creó correctamente ({size} bytes).")
            print(f"Ruta completa: {os.path.abspath(OUTPUT_FILE)}")
            return True
        else:
            print("\n❌ ffmpeg terminó pero no se encontró el archivo de salida.")
            return False

    except FileNotFoundError:
        print("\n❌ Error: ffmpeg no está instalado o no se encontró en la ruta configurada.")
        print("\nComando para instalar ffmpeg en Windows (usando winget):")
        print("  winget install ffmpeg")
        return False

    except subprocess.CalledProcessError as e:
        print(f"\n❌ ffmpeg falló con código de salida {e.returncode}")
        print("\n--- STDERR ---")
        print(e.stderr)
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1:
        texto = sys.argv[1]
    else:
        texto = "Los pulpos tienen sangre azul"

    crear_video(texto)