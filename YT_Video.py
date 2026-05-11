import yt_dlp
import os

# 🔗 Your YouTube playlist link
playlist_url = "https://youtube.com/playlist?list=PLJleHPFe4_yt1vR5qluPsdFFHx-Av2rPy&si=bWpVUVK7LAjcFBaS"

# 📂 Output directory
output_dir = r"C:\Downloads\YouTubeVideos"

# Ensure output folder exists
os.makedirs(output_dir, exist_ok=True)

# 🎥 Progress hook
def progress_hook(d):
    if d['status'] == 'downloading':
        info = d.get('info_dict', {})
        title = info.get('title', 'Unknown title')
        total = info.get('playlist_count', '?')
        index = info.get('playlist_index', '?')
        print(f"\r📥 Downloading {index}/{total}: {title[:60]}...", end='')
    elif d['status'] == 'finished':
        print(f"\n✅ Finished: {d['info_dict'].get('title', 'Unknown title')}")

# ⚙️ yt-dlp options for VIDEO
ydl_opts = {
    'outtmpl': os.path.join(output_dir, '%(playlist_title)s', '%(title)s.%(ext)s'),
    'format': 'bestvideo+bestaudio/best',  # 👈 Get best quality video + audio
    'noplaylist': False,                   # Download entire playlist
    'ignoreerrors': True,                  # Skip unavailable videos
    'progress_hooks': [progress_hook],
    'ffmpeg_location': r'C:\ffmpeg\bin',   # Path to ffmpeg
    'quiet': True,
    'merge_output_format': 'mp4'           # 👈 Ensures final file is .mp4
}

# 🚀 Start downloading playlist
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([playlist_url])

print(f"\n🎉 All videos downloaded successfully to:\n📂 {output_dir}")
