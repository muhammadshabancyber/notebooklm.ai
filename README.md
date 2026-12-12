# notebooklm.ai
# SmartNotebook AI

AI notebook inspired by NotebookLM: upload PDF, DOCX and TXT files, chat with cited answers, and create summaries, flashcards and quizzes with Google Gemini.

## Files
- `app.py` - the whole application (single file)
- `requirements.txt` - Python dependencies

## Deploy on Streamlit Community Cloud
1. Upload these files to a GitHub repository.
2. On https://share.streamlit.io choose **Create app**, pick the repo, branch `main`, main file `app.py`.
3. In **Advanced settings -> Secrets** add:
   ```toml
   GEMINI_API_KEY = "your-gemini-api-key"
   ```
   (free key: https://aistudio.google.com/apikey)

## Run locally
```
pip install -r requirements.txt
set GEMINI_API_KEY=your-key      (Windows)   |   export GEMINI_API_KEY=your-key   (Mac/Linux)
streamlit run app.py
```

Never commit your API key.
