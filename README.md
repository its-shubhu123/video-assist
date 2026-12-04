# 🎙️ AI Meeting Assistant & Intelligence System using RAG

[![Live Demo](https://img.shields.io/badge/Live_Demo-Open_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://video-assist-culeb7jwnys8a2ef6cwmlb.streamlit.app/)

🚀 **Live demo:** https://video-assist-culeb7jwnys8a2ef6cwmlb.streamlit.app/

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-LCEL-000000?style=flat)](https://www.langchain.com/)
[![Gemini](https://img.shields.io/badge/LLM-Google_Gemini-4285F4?style=flat&logo=googlegemini&logoColor=white)](https://aistudio.google.com/)
[![Whisper](https://img.shields.io/badge/ASR-OpenAI_Whisper-00A67E?style=flat&logo=openai&logoColor=white)](https://github.com/openai/whisper)
[![Vector Store](https://img.shields.io/badge/Vector_DB-ChromaDB-6A0DAD?style=flat)](https://www.trychroma.com/)

An end-to-end AI-powered meeting companion that ingests audio/video (uploaded files or YouTube URLs), transcribes the speech (Whisper locally, or Sarvam AI for Hinglish), generates structured summaries, and provides an interactive Retrieval-Augmented Generation (RAG) interface to chat with meeting transcripts.

---

## ✨ Features

- 📥 **Flexible Audio Input:** Upload audio/video files, or download from a YouTube URL (`yt-dlp`). On the hosted app YouTube often blocks downloads (403), so uploading a file is more reliable.
- 🔊 **Audio Preprocessing:** Format normalization, segment chunking, and conversion via `pydub` and `ffmpeg`.
- 🗣️ **Speech-to-Text:** English transcription with **OpenAI Whisper** (runs locally on CPU/GPU via PyTorch).
- 🌐 **Hinglish Support:** Hindi/Hinglish audio is transcribed and translated to English with **Sarvam AI** (needs `SARVAM_API_KEY`).
- 🧠 **Smart Summarization:** Generates a title, summary, key decisions, action items and open questions using **Google Gemini** (free tier) via LangChain LCEL.
- 💬 **RAG-Powered Meeting Q&A:** Vector search powered by **ChromaDB** and **HuggingFace Sentence Transformers** for grounded contextual answering.
- 💻 **Interactive UI:** Clean, reactive dashboard built with **Streamlit**.

---

## 🏗️ System Architecture

```text
[ YouTube URL / Uploaded File ]
              │
              ▼
    [ audio_processor.py ] (yt-dlp / FFmpeg / pydub)
                                  │
                                  ▼
                        [ transcriber.py ] (Whisper Local ASR)
                                  │
                   ┌──────────────┴──────────────┐
                   ▼                             ▼
   [ summarizer.py ]              [ vector_store.py ]
   [ extractor.py ]        (Sentence Transformers + ChromaDB)
 (Gemini: summary, action                 │
  items, decisions, questions)            ▼
                   │              [ rag_engine.py ]
                   │           (Contextual Chat / LCEL)
                   └──────────────┬──────────────┘
                                  ▼
                        [ app.py / main.py ] (Streamlit UI / CLI)
```

---

## Repo structure

```text
├── app.py                 # Streamlit web application frontend
├── main.py                # CLI entrypoint / pipeline orchestration
├── test.py                # Smoke test for the pipeline
├── requirements.txt       # Python dependencies
├── packages.txt           # System packages (ffmpeg) for Streamlit Cloud
├── .env.example           # Environment variables template
├── core/
│   ├── transcriber.py     # Whisper / Sarvam transcription
│   ├── llm.py             # Shared Gemini LLM factory
│   ├── summarizer.py      # Title and summary generation
│   ├── extractor.py       # Action items, decisions, open questions
│   ├── rag_engine.py      # RAG chain and Q&A
│   └── vector_store.py    # ChromaDB setup and embeddings
└── utils/
    └── audio_processor.py # Download, convert and chunk audio
```

---

## Run locally

```bash
pip install -r requirements.txt   # also install ffmpeg on your system
cp .env.example .env              # add GOOGLE_API_KEY (and SARVAM_API_KEY for hinglish)
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this repo to GitHub.
2. At [share.streamlit.io](https://share.streamlit.io), create a new app from this repo with `app.py` as the main file.
3. Under **Advanced settings -> Secrets**, add:
   ```toml
   GOOGLE_API_KEY = "your-key"   # free key: https://aistudio.google.com/apikey
   SARVAM_API_KEY = "your-key"   # only needed for hinglish
   ```
4. `packages.txt` installs ffmpeg automatically.

YouTube links usually fail on Streamlit Cloud with `403 Forbidden` because YouTube blocks cloud servers. Use the file uploader instead.

Note: the free tier has limited memory. If torch + Whisper + sentence-transformers don't fit, set `WHISPER_MODEL=tiny` or host on a larger machine (Hugging Face Space, VM).
