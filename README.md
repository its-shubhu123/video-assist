# 🎙️ AI Meeting Assistant & Intelligence System using RAG

[![Live Demo](https://img.shields.io/badge/Live_Demo-Open_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://video-assist-culeb7jwnys8a2ef6cwmlb.streamlit.app/)

🚀 **Live demo:** https://video-assist-culeb7jwnys8a2ef6cwmlb.streamlit.app/

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-LCEL-000000?style=flat)](https://www.langchain.com/)
[![Gemini](https://img.shields.io/badge/LLM-Google_Gemini-4285F4?style=flat&logo=googlegemini&logoColor=white)](https://aistudio.google.com/)
[![Whisper](https://img.shields.io/badge/ASR-OpenAI_Whisper-00A67E?style=flat&logo=openai&logoColor=white)](https://github.com/openai/whisper)
[![Vector Store](https://img.shields.io/badge/Vector_DB-ChromaDB-6A0DAD?style=flat)](https://www.trychroma.com/)

An end-to-end AI-powered meeting companion that ingests audio/video (local files or YouTube URLs), performs local multi-lingual speech-to-text transcription, generates structured summaries, and provides an interactive Retrieval-Augmented Generation (RAG) interface to chat with meeting transcripts.

---

## ✨ Features

- 📥 **Flexible Audio Extraction:** Download audio directly from YouTube URLs (`yt-dlp`) or upload local audio/video files.
- 🔊 **Audio Preprocessing:** Format normalization, segment chunking, and conversion via `pydub` and `ffmpeg`.
- 🗣️ **Local Speech-to-Text:** High-accuracy offline transcription powered by **OpenAI Whisper** (runs on CPU/GPU via PyTorch).
- 🌐 **Translation Support:** Automatic Hindi-to-English (and multi-language) translation pipelines.
- 🧠 **Smart Summarization:** Generates executive summaries, key decisions, and action items using **Google Gemini** (free tier) via LangChain LCEL.
- 💬 **RAG-Powered Meeting Q&A:** Vector search powered by **ChromaDB** and **HuggingFace Sentence Transformers** for grounded contextual answering.
- 📄 **Export Capabilities:** One-click export of transcripts, summaries, and action points to **PDF** and **TXT**.
- 💻 **Interactive UI:** Clean, reactive dashboard built with **Streamlit**.

---

## 🏗️ System Architecture

```text
[ YouTube URL / Local Audio ]
              │
              ▼
    [ extractor.py ] ──> [ audio_processor.py ] (FFmpeg / pydub)
                                  │
                                  ▼
                        [ transcriber.py ] (Whisper Local ASR)
                                  │
                   ┌──────────────┴──────────────┐
                   ▼                             ▼
        [ summarizer.py ]              [ vector_store.py ]
      (Gemini Key Insights)           (Sentence Transformers + ChromaDB)
                   │                             │
                   │                             ▼
                   │                     [ rag_engine.py ]
                   │                  (Contextual Chat / LCEL)
                   └──────────────┬──────────────┘
                                  ▼
                        [ app.py / main.py ] (Streamlit UI / CLI)
                                  │
                                  ▼
                         [ PDF / TXT Export ]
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

Note: the free tier has limited memory. If torch + Whisper + sentence-transformers don't fit, set `WHISPER_MODEL=tiny` or host on a larger machine (Hugging Face Space, VM).
