# StorySpark — Story Idea Generator

A Flask web application that generates original story ideas from a genre, theme, character type and preferred length.

## Run locally (Windows)

1. Open this folder in VS Code.
2. Open Terminal in VS Code.
3. Create a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

5. Create a file named `.env` in the project root. Copy the contents of `.env.example` into it and replace the placeholder with your API key:

   ```env
   OPENAI_API_KEY=your_actual_key
   OPENAI_MODEL=gpt-4.1-mini
   ```

6. Start the app:

   ```powershell
   py app.py
   ```

7. Visit http://127.0.0.1:5000

## Important security notes

- Never commit `.env` or share your API key.
- `.env` is excluded by `.gitignore`.
- API usage may incur charges. Set a usage budget/limit in your API account and monitor usage.
- Do not put the API key in HTML or JavaScript.

## Deploy on Render

1. Push this project to a GitHub repository (without `.env`).
2. In Render, create a new Web Service and connect the repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Add environment variables `OPENAI_API_KEY` and optionally `OPENAI_MODEL` in Render's Environment settings.
6. Deploy and open the generated URL.
