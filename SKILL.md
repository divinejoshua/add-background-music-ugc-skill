---
name: ugc-add-background-music
description: Use when the user wants to "add background music to video", "mix music into my video", "add a music track to my video", "put background music on my UGC video", or provides a video file and an audio file and wants them combined with the music at a low volume.
version: 1.0.0
---

# UGC Add Background Music Skill

Mix a background music track into any video. The music is automatically reduced to **10% volume** so it stays subtle behind your voiceover — perfect for Reels, TikToks, and YouTube Shorts.

## Prerequisites

FFmpeg only — install once:

```bash
brew install ffmpeg          # macOS
# sudo apt install ffmpeg   # Ubuntu/Debian
```

Verify:
```bash
ffmpeg -version
```

## Quick Start

When the user provides a video and a music file, run:

```bash
python3 ~/.claude/skills/ugc-add-background-music/scripts/add_bg_music.py /path/to/video.mp4 /path/to/music.mp3
```

Output is saved as `video_with_music.mp4` in the same folder as the input video. That's it.

## What It Does

1. **Loads both files** — the video (with its original audio) and the music track
2. **Reduces music to 10%** — applies a volume filter so the background music is subtle
3. **Loops music if needed** — if the music is shorter than the video, it loops automatically
4. **Mixes audio** — blends the original video audio (full volume) with the background music (10%)
5. **Encodes output** — copies the video stream without re-encoding for speed; re-encodes audio as AAC 192k

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `video` | required | Path to the input video file |
| `music` | required | Path to the background music (MP3/WAV/AAC/M4A/etc.) |
| `-o / --output` | auto | Output path (default: `<video>_with_music.mp4`) |
| `--music-volume` | `0.10` | Music volume as decimal — 0.10 = 10%, 0.05 = 5%, 0.20 = 20% |

## Common Customisations

```bash
# Custom output path
python3 add_bg_music.py video.mp4 music.mp3 -o ~/Desktop/final.mp4

# Lower music volume (5%)
python3 add_bg_music.py video.mp4 music.mp3 --music-volume 0.05

# Slightly louder background music (15%)
python3 add_bg_music.py video.mp4 music.mp3 --music-volume 0.15
```

## How to Handle User Requests

When the user says something like "add background music to my video":

1. Ask for the video file path if not provided
2. Ask for the music/audio file path if not provided
3. Run the script with defaults
4. Report the output path when done

If the user mentions a volume preference ("make it quieter", "a bit louder"), map it to `--music-volume` accordingly.

## Troubleshooting

**`ffmpeg: command not found`**
Install FFmpeg: `brew install ffmpeg`

**No audio in output**
The input video may have no audio track. The original audio is required for mixing — if missing, only the music will play.

**Music cuts off before video ends**
This should not happen — the script loops music automatically. If it does, ensure the music file is valid and not corrupted.

**Output file has no video**
Ensure the input video has a valid video stream. Run `ffprobe video.mp4` to inspect.
