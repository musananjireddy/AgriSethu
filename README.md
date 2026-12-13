# AgriSethu

AgriSethu is a web-based agriculture platform designed to provide farmers with useful agricultural information and AI-powered assistance through a simple, multilingual interface.

## Run Locally

From the repository root, run:

```bat
start_project.bat
```

This opens separate backend and frontend terminal windows and starts the browser at
`http://127.0.0.1:5173/`.

The backend runs at `http://127.0.0.1:8000/`.

### Manual Run

Backend:

```bat
cd backend
venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Frontend:

```bat
cd backend\frontend
npm run dev -- --host 127.0.0.1
```

Keep both terminal windows open.

## Normal Updates

Before making changes, inspect the project state:

```bat
git status
```

Do not use `git reset --hard`, `git clean`, or delete the `frontend` directory
unless you have an intentional, backed-up reason. The active React app is in
`backend/frontend`, while older Git-tracked files may still exist in `frontend`.
Because of that layout mismatch, do not stage everything with `git add .`.
Back up the folder and stage only reviewed files until the repository layout is
reconciled.

## External Service Requirements

- Crop analysis uses a hosted Modal API.
- Weather and market data use a hosted Modal API.
- The chatbot and its speech features use hosted services.
- Hugging Face inference can stop if its provider credits are exhausted.
- Crop result speech in Telugu and Hindi uses Azure Speech.

### Configure Telugu and Hindi Speech

Create an [Azure Speech resource](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/rest-text-to-speech#prerequisites)
and copy its key and region from the Azure portal. Azure Speech usage may be
billable; check the current pricing and quota.

1. Copy `backend\.env.example` to `backend\.env`.
2. Set `AZURE_SPEECH_KEY` and `AZURE_SPEECH_REGION` in `backend\.env`.
3. Restart the backend so it loads the new settings.

Never commit `backend\.env` or paste the key into chat. The backend returns
generated audio directly and does not create empty MP3 cache files.

For production crop-result speech, create a Modal Secret named `azure-speech`
with `AZURE_SPEECH_KEY` and `AZURE_SPEECH_REGION`, then deploy
`backend\modal_crop_api.py`. Redeploy the frontend after changing its source.

Check the direct health endpoints:

```bat
curl.exe http://127.0.0.1:8000/
curl.exe https://musananjireddy--agrisethu-crop-ai-api.modal.run/health
curl.exe https://musananjireddy--agrisethu-farm-api-api.modal.run/health
```

## Features

- AI-powered farmer chatbot
- Crop analysis and agricultural assistance
- Weather information
- Agricultural market information
- Multilingual interface
- Voice-enabled chatbot support
- Responsive web interface

## System Overview

AgriSethu consists of a React-based frontend and separately deployed services for AI-powered functionality.

```text
AgriSethu Frontend
       |
       +---- Crop Analysis Service
       |
       +---- Weather Service
       |
       +---- Market Information
       |
       +---- AI Chatbot Backend
                    |
                    +---- Gemini AI