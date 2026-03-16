#!/usr/bin/env python3
"""
ugc-add-background-music: Mixes background music into a video at 10% volume.
The original video audio is preserved at full volume.
"""

import argparse
import subprocess
import sys
import os
from pathlib import Path


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"[ERROR] FFmpeg failed:\n{result.stderr}", file=sys.stderr)
        sys.exit(1)
    return result


def add_background_music(
    video: str,
    music: str,
    output: str,
    music_volume: float = 0.10,
):
    """
    Mix background music into a video.
      - Original video audio: 100% volume
      - Background music: music_volume (default 10%)
      - Music loops if shorter than video, trims if longer
    """
    # Build filter:
    # - amix blends both audio streams
    # - volume filter reduces music track to music_volume
    # - aloop loops music to cover full video duration
    filter_complex = (
        f"[1:a]aloop=loop=-1:size=2e+09,volume={music_volume}[bg];"
        f"[0:a][bg]amix=inputs=2:duration=first:dropout_transition=0[aout]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", video,
        "-i", music,
        "-filter_complex", filter_complex,
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        output,
    ]

    print(f"[ugc-add-background-music] Adding background music...")
    print(f"  Video  : {video}")
    print(f"  Music  : {music}")
    print(f"  Volume : {int(music_volume * 100)}%")
    print(f"  Output : {output}")
    run(cmd)
    print(f"\n[ugc-add-background-music] Done! Saved to: {output}")


def main():
    parser = argparse.ArgumentParser(
        description="Add background music to a video at 10% volume."
    )
    parser.add_argument("video", help="Path to the input video file")
    parser.add_argument("music", help="Path to the background music audio file (MP3/WAV/AAC/etc.)")
    parser.add_argument(
        "-o", "--output",
        help="Output path (default: <video_name>_with_music.mp4)",
        default=None,
    )
    parser.add_argument(
        "--music-volume",
        type=float,
        default=0.10,
        help="Background music volume as a decimal (default: 0.10 = 10%%)",
    )

    args = parser.parse_args()

    for path, label in [(args.video, "video"), (args.music, "music")]:
        if not os.path.isfile(path):
            print(f"[ERROR] {label} file not found: {path}", file=sys.stderr)
            sys.exit(1)

    if args.output is None:
        stem = Path(args.video).stem
        parent = Path(args.video).parent
        args.output = str(parent / f"{stem}_with_music.mp4")

    add_background_music(
        video=args.video,
        music=args.music,
        output=args.output,
        music_volume=args.music_volume,
    )


if __name__ == "__main__":
    main()
