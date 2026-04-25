# Funny Sarcastic AI

A hilarious and sarcastic AI chatbot powered by Google's Gemini API.

## Setup

1. Ensure you have Python installed.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it: `.venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Create a `.env` file with your Google API key: `GOOGLE_API_KEY=your_api_key_here`
6. Run the AI: `python main.py`

## Usage

- Start chatting with the AI.
- Type 'quit' to exit.
- The AI will respond with funny and sarcastic replies.

## Security

The API key is stored in a `.env` file and loaded securely using python-dotenv. Do not commit the `.env` file to version control.

## Troubleshooting

- If API key not found, check your `.env` file.
- Ensure internet connection for API calls.