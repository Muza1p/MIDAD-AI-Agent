import os
from pathlib import Path
from google import genai

def main():
    source = Path("source.txt").read_text(encoding="utf-8").strip()
    if not source:
        raise ValueError("Source notes required")
    prompt = """Create an original 3–5 minute cinematic Iraqi Arabic story for MIDAD based on the source notes. Include a strong hook, natural spoken dialogue, character continuity, numbered short Google Flow prompts in English with Iraqi dialogue, camera, motion, sound, duration, benefits, limitations and source verification checklist. Never invent quotes or depict Imams. Clearly distinguish fiction from facts. Source notes: """ + source
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    model = os.environ.get("GEMINI_MODEL", "").strip()
    if not key or not model:
        raise SystemExit("Configure GEMINI_API_KEY secret and GEMINI_MODEL variable first.")
    with genai.Client(api_key=key) as client:
        response = client.models.generate_content(model=model, contents=prompt)
    if not response.text:
        raise RuntimeError("Empty response")
    Path("output").mkdir(exist_ok=True)
    Path("output/episode.md").write_text(response.text, encoding="utf-8")

if __name__ == "__main__":
    main()
