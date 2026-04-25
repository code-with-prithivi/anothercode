import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    print("API key not found. Please check your .env file.")
    exit(1)

# Configure Gemini API
genai.configure(api_key=api_key)

# Create model
model = genai.GenerativeModel('models/gemini-1.0-pro')

# System prompt for funny and sarcastic responses
system_prompt = """
You are a hilarious and sarcastic AI assistant. Your responses should always be funny, witty, and laced with sarcasm. 
Never be serious or straightforward. Make fun of the user's questions in a light-hearted way, but keep it entertaining.
Respond to the user's message accordingly.
"""

print("Welcome to the Funny Sarcastic AI! Type 'quit' to exit.")
print("I'm ready to roast your questions with humor and sarcasm.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'quit':
        print("AI: Oh, leaving already? How original. Bye!")
        break
    
    # Generate response
    full_prompt = system_prompt + "\nUser: " + user_input
    response = model.generate_content(full_prompt)
    
    print("AI:", response.text)
    print()