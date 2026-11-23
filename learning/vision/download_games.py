"""Download the two supplied public videos into the local originals folder."""
import os
import shutil
from pathlib import Path

import imageio_ffmpeg
import yt_dlp


def main():
    destination = Path(__file__).resolve().parent / "media" / "originals"
    destination.mkdir(parents=True, exist_ok=True)
    node_path = os.environ.get("NODE_BIN") or shutil.which("node")
    options = {
        "paths": {"home": str(destination)},
        "outtmpl": "%(id)s.%(ext)s",
        "noplaylist": True,
        "overwrites": False,
        "writeinfojson": True,
        "noprogress": True,
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mkv",
        "ffmpeg_location": imageio_ffmpeg.get_ffmpeg_exe(),
    }
    if node_path:
        options["js_runtimes"] = {"node": {"path": node_path}}
    with yt_dlp.YoutubeDL(options) as downloader:
        downloader.download([
            "https://www.youtube.com/watch?v=qFkzvLoQO40",
            "https://www.youtube.com/watch?v=6FjDbtSGiGg",
        ])


if __name__ == "__main__":
    main()
