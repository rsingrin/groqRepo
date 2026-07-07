import os
from dotenv import load_dotenv
# Load variables from the .env file
from groq import Groq


load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "give me a weirdly urgent and persuasive discussion on cheese",
        }
    ],
    model="llama-3.3-70b-versatile",
)

print(chat_completion.choices[0].message.content)