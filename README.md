# ⚡ DopaLearn

**Engagement-driven microlearning powered by a multi-agent AI pipeline.**

DopaLearn takes any learning topic and generates a focused, curiosity-based 2-minute learning burst using a 3-agent CrewAI workflow backed by Google Gemini (or OpenAI).

---

## 📸 What It Does

Enter a topic → get:

| Section | Description |
|---|---|
| 🪝 Curiosity Hook | An intriguing question or surprising fact |
| 📖 Micro-Lesson | A clear 4–6 sentence explanation (≤120 words) |
| 🔗 Analogy | A real-world comparison that makes it click |
| 🎯 Quick Challenge | One MCQ or True/False to test understanding |
| 🏆 Reward Message | An encouraging, professional closing line |
| 🚀 Next Topic | A teaser for what to explore next |

---

## 🏗️ Architecture

```
User Input (topic, difficulty, tone)
        │
        ▼
┌─────────────────────┐
│  Agent 1            │
│  Topic Analyzer     │  ← Finds the single most important concept
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Agent 2            │
│  Engagement Designer│  ← Builds hook, lesson, analogy, reward, teaser
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Agent 3            │
│  Challenge Maker    │  ← Creates one active learning question
└─────────┬───────────┘
          │
          ▼
    Streamlit UI
```

---

## 🚀 Quick Start

### 1. Clone / download the project

```bash
git clone https://github.com/yourname/dopalearn.git
cd dopalearn
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

```bash
cp .env.example .env
# Open .env and add your GEMINI_API_KEY (or OPENAI_API_KEY)
```

Get a free Gemini API key at: https://aistudio.google.com/app/apikey

### 5. Run the app

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`.

---

## 🧪 Sample Test

**Topic:** `Neural Networks`  
**Difficulty:** `Beginner`  
**Tone:** `Fun`

Expected output style:

- **Hook:** "Why do neural networks sometimes fail at things humans find effortlessly easy?"
- **Micro-Lesson:** Neural networks are inspired by the brain. They consist of layers of nodes (neurons) that pass signals to each other. During training, the network sees many examples and adjusts its internal weights — like tuning dials — until it gets better at the task. It doesn't follow rules; it learns patterns.
- **Analogy:** Think of it like a student who learns to recognize cats by looking at thousands of cat photos, not by reading a definition.
- **Challenge:** True or False — "A neural network learns by being given explicit rules to follow."  
  **Answer:** False — it learns from examples, not rules.
- **Reward Message:** "Nice work — you've just grasped the core intuition behind modern AI."
- **Next Topic:** "Want to see how backpropagation helps the network correct its own mistakes?"

---

## 📁 Project Structure

```
dopalearn/
├── app.py                  ← Streamlit entry point
├── agents/
│   ├── __init__.py
│   ├── topic_analyzer.py   ← Agent 1
│   ├── engagement_designer.py  ← Agent 2
│   └── challenge_maker.py  ← Agent 3
├── crew/
│   ├── __init__.py
│   └── learning_crew.py    ← Crew + task definitions + LLM setup
├── utils/
│   ├── __init__.py
│   ├── formatter.py        ← Parses raw agent output into structured dict
│   └── prompts.py          ← Static UI copy
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GEMINI_API_KEY` | Yes (or OpenAI) | Google Gemini API key |
| `OPENAI_API_KEY` | Yes (or Gemini) | OpenAI API key |
| `LLM_MODEL` | No | Model string (default: `gemini/gemini-1.5-flash`) |

---

## 🔮 Future Enhancements

This MVP is intentionally minimal. Here's where it could grow:

1. **Spaced Repetition** — Re-surface topics at intervals based on learner forgetting curves. Store session history locally (SQLite) and prompt review at the right time.

2. **Learner Profile Personalization** — Let users set their background (e.g., "I'm a CS student") so agents tailor analogies and vocabulary accordingly.

3. **Streaks & Badges** — Track daily learning streaks and award milestone badges (e.g., "5-day streak", "10 topics explored") to encourage consistency.

4. **Topic Knowledge Graph** — Visualize how topics relate to each other using a graph view. Show prerequisite chains and suggested learning paths.

5. **Quiz History & Progress Tracker** — Save challenge results per topic, show accuracy over time, and flag weak areas for review.

---

## 📝 Notes

- Content is AI-generated and should be treated as a learning aid, not a primary reference.
- The app makes no claims about neurological effects — it is an **engagement-driven active learning tool**.
- This is a mini-project / prototype, not a production system.

---

## 📄 License

MIT — free to use, modify, and build on.
