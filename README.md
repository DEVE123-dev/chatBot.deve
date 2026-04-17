# chatDEVE - AI Chatbot

A sleek AI chatbot powered by Groq's Llama 3.3 70B model with a black and gold themed interface.

## Features

- Lightning fast responses using Groq API
- Completely free to use
- Clean black and gold UI
- Chat history management
- Built with Streamlit

## Setup

### Prerequisites

- Python 3.14+
- uv (Python package manager)

### Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd chatbot.deve
```

2. Install uv if you haven't already:
```bash
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

3. Install dependencies:
```bash
uv sync
```

4. Create a `.env` file in the root directory:
```bash
GROQ_API_KEY=your_groq_api_key_here
```

5. Get your free Groq API key:
   - Go to https://console.groq.com/
   - Sign up for a free account
   - Create an API key at https://console.groq.com/keys
   - Add it to your `.env` file

## Usage

Run the chatbot:
```bash
uv run streamlit run chatbot_app.py
```

The app will open in your browser at `http://localhost:8501`

## Project Structure

```
chatbot.deve/
├── chatbot_app.py    # Main Streamlit application
├── main.py           # Simple CLI chatbot
├── app.py            # Demo Streamlit app
├── .env              # Environment variables (not in git)
├── pyproject.toml    # Project dependencies
└── README.md         # This file
```

## Technologies Used

- **Streamlit** - Web interface
- **Groq API** - AI model inference
- **Llama 3.3 70B** - Language model
- **uv** - Fast Python package manager
- **python-dotenv** - Environment variable management

## License

MIT License
