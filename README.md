---
title: raj-avatar
app_file: app.py
sdk: gradio
sdk_version: 6.14.0
---

# Digital Twin

A Gradio chat app that represents a person's professional background and career experience. It uses Google's Gemini API through its OpenAI-compatible endpoint, and can send Pushover notifications when a visitor leaves contact details or asks a question the assistant cannot answer.

Deployed app: <https://agent-twin-apb0.onrender.com/>

## Project structure

```text
agent_twin/
├── app.py            # Gradio chat interface and Gemini conversation/tool-call loop
├── context.py        # Builds the twin's system prompt from the profile and LinkedIn PDF
├── tools.py          # Contact/unknown-question tools and Pushover notifications
├── simplechat.py     # Small standalone Gemini chat helper
├── styles.py         # Gradio interface styling, JavaScript, and example prompts
├── summary.txt       # Professional profile used in the twin's context
├── linkedin.pdf      # LinkedIn profile source text used to build the context
├── requirements.txt  # Python dependencies
└── .env.example      # Example environment variable names
```

## Requirements

- Python 3.12 (the checked-in virtual environment uses Python 3.12)
- [uv](https://docs.astral.sh/uv/)
- A Google AI Studio API key
- Pushover user and application keys to receive contact and unanswered-question notifications

## Set up and run with uv

Run these commands from the project directory (the directory containing `app.py`):

```bash
uv venv --python 3.12
uv pip install --python .venv/bin/python -r requirements.txt
cp .env.example .env
```


Fill in the values in `.env`, then start the app:

```bash
uv run --python .venv/bin/python app.py
```

Open the local URL printed by Gradio (usually <http://127.0.0.1:7860>) in your browser. Stop the server with `Ctrl+C`.

On Windows PowerShell, use the Windows virtual-environment interpreter path:

```powershell
uv venv --python 3.12
uv pip install --python .venv\Scripts\python.exe -r requirements.txt
Copy-Item .env.example .env
uv run --python .venv\Scripts\python.exe app.py
```

Install uv using the instructions for your operating system in the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

## Environment variables

Set the following values in `.env`:

```dotenv
GOOGLE_API_KEY=your_google_ai_studio_api_key
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_application_token
```

Create a Google AI Studio API key at <https://aistudio.google.com/api-keys>. Get the Pushover user key and create an application token at <https://pushover.net/>. Pushover is used by the app's contact and unanswered-question tools.

Keep `.env` private; it is excluded from version control. Do not commit API keys or notification tokens.

## How it works

1. `app.py` loads the environment variables and creates a Gradio chat interface.
2. `context.py` reads `summary.txt` and extracts text from `linkedin.pdf` to build the digital twin's system prompt. Run the app from this project directory so these relative file paths resolve.
3. Each chat turn is sent to Gemini using the model and endpoint configured in `app.py`.
4. If Gemini requests a tool call, `tools.py` records contact details or unanswered questions by sending a Pushover notification. The app returns the resulting response to the chat.

The deployed service is hosted on Render. To deploy your own copy, configure the required environment variables in your hosting provider and use `app.py` as the Gradio entry point.
