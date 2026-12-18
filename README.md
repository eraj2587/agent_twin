---
title: raj-avatar
app_file: app.py
sdk: gradio
sdk_version: 6.14.0
---

Deployed version of this service available at https://agent-twin-apb0.onrender.com/
You can deploy on https://dashboard.render.com/


Installation and run steps
1. Go to project directory 
2. Download UV curl -LsSf https://astral.sh/uv/install.sh | sh
3. uv venv
4. uv pip install -r requirements.txt     # install into it
5. uv run app.py

Prerequisties
- Need to have google ai api key and you can obtain one from here https://aistudio.google.com/api-keys
- Configure user key and app key from https://pushover.net/ and install app in your mobile to get notifications. 
- Configure .env file with your keys