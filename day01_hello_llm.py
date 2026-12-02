import os
from dotenv import load_dotenv
from groq import Groq

# Load the API key from the .env file
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Send a message to the LLM
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "You are a helpful assistant. Keep answers short."},
        {"role": "user", "content": "Explain what an AI agent is in 3 simple lines."},
    ],
)

# Print the answer
print(response.choices[0].message.content)