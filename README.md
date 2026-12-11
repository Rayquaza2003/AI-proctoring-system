# AI Proctoring System

A Streamlit app that checks whether a computer is ready for a proctored exam: open apps and Chrome tabs, USB and display devices, Bluetooth, background noise, the webcam (face count and movement) and Chrome extensions. An LLM (NVIDIA Nemotron via OpenRouter) judges each check and gives a final verdict.

It checks the machine it runs on, so each candidate runs it locally.

## Run

macOS needs PortAudio first: `brew install portaudio`.

```
git clone https://github.com/Rayquaza2003/AI-proctoring-system.git
cd AI-proctoring-system
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
export OPENROUTER_API_KEY=sk-or-...   # from openrouter.ai/keys
PATH="$PWD/.venv/bin:$PATH" streamlit run llm.py --server.address 127.0.0.1
```

Open http://localhost:8501 and press "Check System compatibility". Allow camera and microphone access when asked.

The Bluetooth check works on Linux only (`bluetoothctl`).
