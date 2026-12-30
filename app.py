import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
app = Flask(__name__)

GENRES = ["Fantasy", "Science Fiction", "Romance", "Mystery", "Thriller",
          "Horror", "Historical Fiction", "Adventure", "Comedy", "Drama"]
THEMES = ["Redemption", "Revenge", "Friendship", "Survival", "Forbidden Love",
          "Identity", "Courage", "Betrayal", "Hope", "Coming of Age"]
CHARACTERS = ["Reluctant Hero", "Evil Genius", "Disgraced Noblewoman",
              "Former Villain", "Teenage Inventor", "Talking Animal",
              "Lonely Wanderer", "Detective", "Rebel Leader", "Ordinary Person"]

@app.get("/")
def home():
    return render_template("index.html", genres=GENRES, themes=THEMES, characters=CHARACTERS)

@app.post("/generate")
def generate():
    data = request.get_json(silent=True) or {}
    genre = str(data.get("genre", "")).strip()
    theme = str(data.get("theme", "")).strip()
    character = str(data.get("character", "")).strip()
    length = str(data.get("length", "Medium")).strip()

    if not all([genre, theme, character]):
        return jsonify(error="Please provide a genre, theme and main character."), 400
    if any(len(value) > 100 for value in [genre, theme, character]):
        return jsonify(error="Each input must be 100 characters or fewer."), 400
    if length not in {"Short", "Medium", "Long"}:
        length = "Medium"

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return jsonify(error="The app is running, but AI generation is not configured yet. Add your OpenAI API key to the .env file, then restart the app."), 503

    prompt = (
        f"Create an original and engaging story idea in the {genre} genre. "
        f"The central theme should be {theme}, and the main character should be {character}. "
        f"Length preference: {length}. "
        "Return a creative title followed by a synopsis. The synopsis must be "
        "3-5 sentences for Short, 5-7 sentences for Medium, or 8-10 sentences for Long. "
        "Then include a short section called 'Why this story works' with one sentence. "
        "Do not copy existing copyrighted stories. Use clear headings."
    )

    try:
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            input=prompt
        )
        story = response.output_text.strip()
        if not story:
            raise RuntimeError("The AI returned an empty response.")
        return jsonify(story=story)
    except Exception as exc:
        app.logger.exception("Story generation failed")
        return jsonify(error="Story generation failed. Check your API key, API billing and network connection, then try again."), 502

import os

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )