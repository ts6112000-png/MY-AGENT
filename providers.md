# Connecting AI media providers

This repository intentionally keeps provider choice separate from the renderer. Image, video, and speech generation services have different APIs, pricing, licensing, and output formats.

## Provider adapter contract

Create an adapter that accepts a scene prompt and returns a local file path:
- `generate_image(prompt, output_path) -> output_path`
- `generate_video(image_path, prompt, duration_seconds, output_path) -> output_path`
- `generate_speech(text, voice, output_path) -> output_path`

The adapter should:
1. Read API keys from environment variables, never hard-code secrets.
2. Follow the provider's current API documentation and usage limits.
3. Save generated media to the scene filenames in `project.json`.
4. Retry transient failures with bounded retries.
5. Log errors and never mark a scene complete unless the file exists and is valid.

## Example environment file

Copy `.env.example` to `.env` and fill only the provider keys you actually use. Do not commit `.env`.

No provider is bundled or called by default. This prevents accidental charges and avoids pretending a generation happened when no provider is configured.
