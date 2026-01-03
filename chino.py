import yt_dlp

def descargar_video(url):
    opciones = {
        "format": "bestvideo[ext=mp4][height<=1080]+bestaudio[ext=m4a]/best",
        "merge_output_format": "mp4",
        "outtmpl": "%(title)s.%(ext)s",
        "cookiefile": "cookies.txt",  # <-- archivo exportado
    }

    with yt_dlp.YoutubeDL(opciones) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    url = input("URL del video privado: ")
    descargar_video(url)
