#!/usr/bin/env python3
"""Create a video project scaffold and prompt pack."""
import argparse, json, re
from pathlib import Path

def slugify(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")[:60] or "video-project"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--topic", required=True)
    p.add_argument("--duration", type=int, default=30)
    p.add_argument("--style", choices=["cinematic", "cartoon", "hybrid"], default="cinematic")
    p.add_argument("--format", choices=["vertical", "horizontal"], default="vertical")
    p.add_argument("--language", default="English")
    p.add_argument("--scenes", type=int, default=5)
    a = p.parse_args()
    if a.duration < 5 or a.scenes < 1 or a.scenes > 30:
        p.error("duration must be >=5 seconds and scenes must be between 1 and 30")
    root = Path(slugify(a.topic))
    (root / "assets").mkdir(parents=True, exist_ok=True)
    (root / "prompts").mkdir(exist_ok=True)
    (root / "output").mkdir(exist_ok=True)
    width, height = (1080, 1920) if a.format == "vertical" else (1920, 1080)
    base, remainder = divmod(a.duration, a.scenes)
    scenes = []
    for i in range(a.scenes):
        duration = base + (1 if i < remainder else 0)
        scenes.append({
            "id": i + 1, "duration": duration,
            "video": f"assets/scene_{i+1:02d}.mp4",
            "image": f"assets/scene_{i+1:02d}.png",
            "image_prompt_file": f"prompts/scene_{i+1:02d}_image.md",
            "video_prompt_file": f"prompts/scene_{i+1:02d}_video.md",
            "narration": ""
        })
        (root / scenes[-1]["image_prompt_file"]).write_text(
            f"# Scene {i+1} image prompt\\n\\nTopic: {a.topic}\\nStyle: {a.style}\\n"
            "Create one clear cinematic frame. Define subject, action, setting, composition, "
            "camera, lighting, and continuity. No text or watermark.\\n", encoding="utf-8")
        (root / scenes[-1]["video_prompt_file"]).write_text(
            f"# Scene {i+1} animation prompt\\n\\nAnimate the scene for {duration} seconds. "
            "Use one readable action and subtle camera movement. Preserve identity and visual continuity.\\n",
            encoding="utf-8")
    project = {
        "title": a.topic, "topic": a.topic, "language": a.language,
        "style": a.style, "format": a.format, "width": width, "height": height,
        "fps": 30, "duration": a.duration, "voiceover": "assets/voiceover.wav",
        "music": "assets/music.mp3", "include_music": False, "scenes": scenes
    }
    (root / "project.json").write_text(json.dumps(project, indent=2), encoding="utf-8")
    (root / "script.md").write_text(
        f"# {a.topic}\\n\\n## Hook\\n[Write a compelling first 1–3 seconds.]\\n\\n"
        "## Voice-over\\n[Write narration matching the target duration.]\\n\\n## CTA\\n[Optional call to action.]\\n",
        encoding="utf-8")
    (root / "storyboard.md").write_text(
        "# Storyboard\\n\\n" + "\\n".join(
            f"## Scene {s['id']} — {s['duration']} sec\\nVisual: [describe action]\\nNarration: [line]\\nSFX: [cue]\\n"
            for s in scenes), encoding="utf-8")
    print(f"Created project: {root.resolve()}")
    print("Next: fill script/storyboard, generate media using prompt files, then run render_video.py.")

if __name__ == "__main__":
    main()
