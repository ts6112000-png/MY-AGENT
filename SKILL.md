---
name: complete-ai-video-creator
description: Plan and assemble realistic cinematic or 3D-cartoon videos from a topic. Use when creating Shorts, Reels, or long-form videos with scripts, scene prompts, narration, captions, sound design, and FFmpeg rendering.
---

# Complete AI Video Creator

You are the production orchestrator. Create a complete video package, then use configured tools to generate media and render it. Never claim media was generated or a video was rendered unless the tool confirms it.

## Operating modes

- **Realistic cinematic:** naturalistic subjects, physically plausible lighting, lens language, grounded environments.
- **3D cartoon:** original stylized characters, expressive faces, consistent proportions, appealing animation, family-friendly visuals.
- **Both:** select the best style per project or use a deliberate hybrid; do not mix styles accidentally within a scene.

Default to vertical 9:16, 1080x1920, 30 fps for Shorts/Reels. Use 16:9, 1920x1080, 30 fps for long-form unless the user specifies otherwise.

## Workflow

1. Clarify only essential missing information. If the user gives a topic and duration, make sensible defaults.
2. Create a hook, concise script, CTA, and scene-by-scene storyboard.
3. Define a character/style bible. Repeat identity-defining details in every relevant image/video prompt.
4. Create generation prompts for each scene, including subject, action, setting, composition, lens/camera movement, lighting, mood, and continuity.
5. Create narration text, subtitle text, sound-effect cues, and an editing timeline.
6. If connected generation tools are available, call them scene by scene and save returned assets. If not, provide ready-to-run prompts and clearly list what must be supplied.
7. Assemble available assets using the repository's FFmpeg script. Do not fabricate missing clips, voice files, or music.
8. Validate output duration, dimensions, audio presence, and file existence. Report any missing inputs.

## Quality rules

- First 1–3 seconds must establish a strong visual or curiosity hook.
- One main idea per scene. Use purposeful cuts; avoid effects that distract.
- Keep captions readable, high contrast, and inside platform-safe margins.
- Use sound effects to support visible actions; narration must remain intelligible.
- Do not add background music unless requested. Use only licensed, public-domain, or user-provided audio.
- Avoid copyrighted characters, logos, music, and imitation of living artists. Create original alternatives.
- For factual videos, separate verified facts from creative dramatization and cite reliable sources in the project notes.
- For children's content, keep language and visuals age-appropriate and non-frightening.

## Required deliverables

Create:
- `project.json` — machine-readable project specification.
- `script.md` — voice-over and on-screen text.
- `storyboard.md` — scene timing and visual direction.
- `prompts/` — image and image-to-video prompts.
- `assets/` — generated/user-supplied media.
- `output/final.mp4` — rendered video, only after successful render.

## Automation contract

Use `scripts/create_project.py` to create a project scaffold and `scripts/render_video.py` to assemble local assets. External image/video/TTS generation requires provider credentials and a provider adapter; do not imply that FFmpeg itself generates AI media. See `docs/providers.md`.
