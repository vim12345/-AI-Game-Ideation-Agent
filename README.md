# AI Game Ideation Agent - Solution (offline prototype)

This repository contains an offline prototype of an AI Game Ideation Agent for StareOut Games.
It demonstrates:
- merging mechanics from two of seven source games (logic is deterministic/randomized)
- generating five game ideas in the required output format
- producing simple, consistent game-like mockup screenshots (PIL-based placeholders)

**Important:** The mockups are intentionally generated locally as high-quality placeholders.
For production-grade screenshots matching the art style in the brief, the `generator/image_generator.py`
shows where to plug in an image-generation API (Stable Diffusion / Midjourney / DALL·E) with reference images.

## Files
- `data/games.json` — parsed source games (from the provided PDFs)
- `agent/main.py` — core agent that produces 5 ideas and mockups
- `generator/image_generator.py` — simple PIL mockup generator; extend to use API + reference images
- `sample_output/` — contains generated `ideas.md`, `ideas.json`, and mockup PNGs
- `run.sh` — run the agent locally

## How to run
1. (Optional) Create a Python virtual environment and install pillow:
   ```
   python -m venv venv
   source venv/bin/activate
   pip install pillow
   ```

2. Run the agent:
   ```
   python agent/main.py --count 5
   ```

3. Output will appear in `sample_output/ideas.md` and PNG files.

## Notes on Challenge 2 (Image generation with reference images)
The key to high-quality screenshots is providing **reference images** to the image generation model.
Your production workflow should:
1. Collect 6–10 real screenshots from the 7 source games (these are included in the original task assets).
2. Use an image-generation API that supports image conditioning (img2img / image prompt + mask).
   - For example: Stable Diffusion img2img, Midjourney Remix, or APIs supporting image uploads.
3. Compose prompts that specify:
   - Exact UI layout (grid size, header text), color palette, and object types (holes, buses, threads).
   - Provide the reference images as inputs and request style transfer / composition.
4. Post-process produced images to add HUD elements (timer, slot icons) programmatically.

This repo includes code hooks where to integrate such an API.

