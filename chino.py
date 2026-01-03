import yt_dlp
import os

def descargar_video(url, cookiefile="cookies.txt"):
    """Descarga un video y retorna el archivo en bytes"""
    opciones = {
        "format": "bestvideo[ext=mp4][height<=1080]+bestaudio[ext=m4a]/best",
        "merge_output_format": "mp4",
        "outtmpl": "%(title)s.%(ext)s",
        "cookiefile": cookiefile if os.path.exists(cookiefile) else None,
        "noplaylist": True,
        "quiet": False,
        "no_warnings": False
    }

    # Descargar el video
    with yt_dlp.YoutubeDL(opciones) as ydl:
        info_dict = ydl.extract_info(url, download=True)
        title = info_dict.get("title", "video")
    
    # Leer el archivo descargado
    video_file = f"{title}.mp4"
    if os.path.exists(video_file):
        with open(video_file, "rb") as f:
            video_bytes = f.read()
        # Eliminar el archivo local después de leerlo
        os.remove(video_file)
        return video_bytes, title
    else:
        raise FileNotFoundError(f"No se pudo encontrar el archivo descargado: {video_file}")

if __name__ == "__main__":
    url = input("URL del video privado: ")
    descargar_video(url)
