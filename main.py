# Load environment variables from .env file
from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def main():
    print("Hello from chatbot-deve!")
    
    # Use the Groq chat API to generate a response to a question
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that provides concise answers to questions!"},
            {"role": "user", "content": "What is the capital of France?"}
        ]
    )
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
