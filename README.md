# 🛡️ PhishGuard AI

AI-powered phishing email detection application.

## About

PhishGuard AI analyzes suspicious emails using Google Gemini to identify potential phishing attempts, social engineering techniques and security threats.

## Features

- AI-powered contextual email analysis
- Risk score from 0 to 100
- Threat classification
- Detection of suspicious indicators
- Structured JSON responses
- Prompt injection awareness
- API error handling
- Interactive Streamlit interface

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- Requests
- Python-dotenv
- Git & GitHub

## Installation

```bash
git clone https://github.com/senorcans-cloud/PhishGuard-AI.git
cd PhishGuard-AI
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```dotenv
GEMINI_API_KEY=your_api_key
```

Never commit your API key to GitHub.

## Usage

Web interface:

```bash
python -m streamlit run app.py
```

Command-line interface:

```bash
python main.py
```

## Security & Limitations

- AI-generated assessments may contain errors.
- A low risk score does not guarantee email safety.
- URLs are analyzed textually, not scanned by external security services.
- Use fictional emails only, as content is sent to Google Gemini.
- Authentication and application-level rate limiting are not implemented.

## Project Status

Educational MVP developed as part of a AI hackathon training program.