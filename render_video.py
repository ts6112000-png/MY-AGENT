#!/usr/bin/env python3
"""Assemble scene clips or stills into an MP4 using FFmpeg."""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path

def run(cmd):
    subprocess.run(cmd, check=True)

def has_audio(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
         "stream=codec_type", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True)
    return bool(result.stdout.strip())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default="project.json")
    ap.add_argument("--no-music", action="store_true")
    args = ap.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        sys.exit("FFmpeg and ffprobe must be installed and available on PATH.")
    project_path = Path(args.project).resolve()
    project = json.loads(project_path.read_text(encoding="utf-8"))
    root = project_path.parent
    outdir = root / "output"
    outdir.mkdir(exist_ok=True)
    width, height, fps = project.get("width", 1080), project.get("height", 1920), project.get("fps", 30)
    with tempfile.TemporaryDirectory() as td:
        normalized = []
        for idx, scene in enumerate(project["scenes"], 1):
            clip = root / scene.get("video", "")
            still = root / scene.get("image", "")
            duration = int(scene.get("duration", 5))
            target = Path(td) / f"scene_{idx:03d}.mp4"
            if clip.is_file():
                source_args = ["-i", str(clip)]
                vf = f"scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps},format=yuv420p"
                run(["ffmpeg", "-y", *source_args, "-t", str(duration), "-vf", vf,
                     "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "20", str(target)])
            elif still.is_file():
                vf = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},zoompan=z='min(zoom+0.0008,1.08)':d={duration*fps}:s={width}x{height}:fps={fps},format=yuv420p"
                run(["ffmpeg", "-y", "-loop", "1", "-i", str(still), "-t", str(duration),
                     "-vf", vf, "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "20", str(target)])
            else:
                sys.exit(f"Missing media for scene {idx}: expected {clip} or {still}")
            normalized.append(target)
        concat_file = Path(td) / "concat.txt"
        concat_file.write_text("".join(f"file '{p.as_posix()}'\\n" for p in normalized), encoding="utf-8")
        silent = Path(td) / "joined.mp4"
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
             "-c:v", "copy", str(silent)])
        voice = root / project.get("voiceover", "assets/voiceover.wav")
        music = root / project.get("music", "assets/music.mp3")
        final = outdir / "final.mp4"
        inputs = ["-i", str(silent)]
        filters = []
        if voice.is_file():
            inputs += ["-i", str(voice)]
            filters.append("[1:a]aresample=48000,apad[voice]")
        use_music = project.get("include_music", False) and not args.no_music and music.is_file()
        if use_music:
            inputs += ["-i", str(music)]
            if voice.is_file():
                filters.append("[2:a]volume=0.12,aresample=48000[music]")
                filters.append("[voice][music]amix=inputs=2:duration=first:dropout_transition=2[aout]")
            else:
                filters.append("[1:a]volume=0.12,aresample=48000[aout]")
        elif voice.is_file():
            filters.append("[voice]anull[aout]")
        cmd = ["ffmpeg", "-y", *inputs]
        if filters:
            cmd += ["-filter_complex", ";".join(filters), "-map", "0:v:0", "-map", "[aout]"]
        else:
            cmd += ["-map", "0:v:0"]
        cmd += ["-c:v", "copy"]
        if filters:
            cmd += ["-c:a", "aac", "-b:a", "192k"]
        cmd += ["-movflags", "+faststart", str(final)]
        run(cmd)
    print(f"Rendered: {final}")
    print("Check the result before publishing.")

if __name__ == "__main__":
    main()
