# 🎙️ Nova - Voice Assistant

"A Python-based Voice Assistant that listens for a wake word "Nova" and understands voice commands to perform tasks such as answering queries, opening applications, and providing information — responding just like a real assistant!"

## 📸 Demo

```
Nova: Hello! I am Nova, your personal voice assistant. How may I help you?

Recognizing....
Listening...
Heard: Nova
Wake word detected!
Nova: Yes, I'm listening!
Nova Active..
Command: what is the time
Nova: Current time is 12:27 AM

Recognizing....
Listening...
Sorry, couldn't understand the audio.
Recognizing....
Listening...
Heard: Nova
Wake word detected!
Nova: Yes, I'm listening!
Nova Active..
Command: open youtube
Nova: Opening YouTube!

Recognizing....
Listening...
Heard: Nova
Wake word detected!
Nova: Yes, I'm listening!
Nova Active..
Command: open google
Nova: Opening Google!

Recognizing....
Listening...
Heard: Nova
Wake word detected!
Nova: Yes, I'm listening!
Nova Active..
Command: play tujhko
Nova: Playing tujhko for you! 🎵

Recognizing....
Listening...
Heard: Nova
Wake word detected!
Nova: Yes, I'm listening!
Nova Active..
Command: how are you
Nova: I am doing great! What about you?

Recognizing....
Listening...
Heard: Nova
Wake word detected!
Nova: Yes, I'm listening!
Nova Active..
Command: bye
Nova: Goodbye! Take care!
```

## ✨ Features

- 🎤 Wake word detection — say "Nova" to activate
- 🎵 Play any song automatically on YouTube
- 🌐 Open websites — YouTube, Google, Facebook, LinkedIn
- 🕐 Tell current time
- 💬 Answer basic questions
- 👩 Female voice (Microsoft Zira)
- 🔁 Continuous listening loop

## 📁 Project Structure

```
Nova-Voice-Assistant/
├── main.py        # Main assistant logic
└── README.md      # You are here!
```

## 🚀 How to Run

**1. Clone the repo**
```bash
git clone https://github.com/Khushi6307/Nova-Voice-Assistant.git
cd Nova-Voice-Assistant
```

**2. Install dependencies**
```bash
pip install speechrecognition pyttsx3 pyaudio pywhatkit
```

**3. Run**
```bash
python main.py
```

## 📦 Libraries Used

| Library | Purpose |
|---|---|
| `speech_recognition` | Convert voice to text |
| `pyttsx3` | Text to speech (female voice) |
| `pyaudio` | Microphone access |
| `pywhatkit` | Play songs on YouTube |
| `webbrowser` | Open websites |

## 🧠 Concepts Used

- Speech Recognition
- Text to Speech (TTS)
- Wake word detection
- Exception handling
- Functions and loops
- Web automation

## 👩‍💻 Author

**Khushi Sharma**
GitHub: [https://github.com/Khushi6307](https://github.com/Khushi6307)
