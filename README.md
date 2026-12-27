# Complete AI Video Creator

A Claude-friendly skill and local FFmpeg pipeline for producing realistic cinematic and 3D-cartoon videos.

## What it automates

- Generates a project brief, script, storyboard, and per-scene prompt files from a topic.
- Organizes generated or user-provided clips, narration, music, and sound effects.
- Renders a finished MP4 from supplied scene clips with FFmpeg.
- Supports vertical Shorts/Reels and horizontal long-form projects.

**Important:** This repository does not contain an AI image/video model. For truly automatic media generation, connect an image/video/TTS provider as described in [`docs/providers.md`](docs/providers.md). Without provider credentials, it creates production-ready prompts and can render media you supply.

## Requirements

- Python 3.10+
- FFmpeg and ffprobe installed and available on PATH
- Claude Code or another Claude environment that supports skills (for the skill instructions)

## Install

```bash
git clone https://github.com/YOUR_USERNAME/complete-ai-video-creator.git
cd complete-ai-video-creator
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

Install FFmpeg separately:
- Windows: `winget install Gyan.FFmpeg`
- macOS: `brew install ffmpeg`
- Ubuntu/Debian: `sudo apt install ffmpeg`

Check:
```bash
ffmpeg -version
ffprobe -version
```

## Create a project

```bash
python scripts/create_project.py \
  --topic "Why do stars twinkle?" \
  --duration 30 \
  --style cinematic \
  --format vertical \
  --language English
```

For cartoon:
```bash
python scripts/create_project.py --topic "A tiny alien loses its hat" --duration 30 --style cartoon --format vertical
```

For mixed style, use `--style hybrid`.

## Add your media

Place one video clip per scene in `assets/` using the filenames listed in `project.json`, for example:
- `assets/scene_01.mp4`
- `assets/scene_02.mp4`
- narration: `assets/voiceover.wav` (optional)
- background music: `assets/music.mp3` (optional; only if licensed and requested)

You can also use still images named `assets/scene_01.png`; FFmpeg will create a short motion clip from each still.

## Render

```bash
python scripts/render_video.py --project project.json
```

Output: `output/final.mp4`

Optional:
```bash
python scripts/render_video.py --project project.json --no-music
```

## Claude skill setup

### Claude Code
Copy this repository's `SKILL.md` into your Claude Code skills directory as:
`.claude/skills/complete-ai-video-creator/SKILL.md`

Then restart/reload Claude Code. In a project, ask:
> Use the complete-ai-video-creator skill to make a 30-second vertical video about [topic]. Use a 3D cartoon style. Create the script, storyboard, prompts, and project files.

### Claude.ai
If your Claude plan/interface supports custom skills, package the skill folder according to the current Claude Skills upload instructions and upload it. Otherwise, paste `SKILL.md` into a Project's instructions. Interface availability may vary.

## GitHub upload

1. Create a new GitHub repository named `complete-ai-video-creator`.
2. Upload the files from this folder, or run:

```bash
git init
git add .
git commit -m "Initial AI video creator skill"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/complete-ai-video-creator.git
git push -u origin main
```

## Limitations

FFmpeg assembles media; it does not create AI video, images, or voices. Provider integration is required for end-to-end generation. Review generated content, rights, factual accuracy, and platform requirements before publishing.
