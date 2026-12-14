from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
history = []

while True:
    question = input("שאלה: ")
    if question == "exit":
        break
    history.append({"role": "user", "content": question})
    response = client.responses.create(
        model="gpt-6-luna",
        input=history
    )
    print(response.output_text)
    print("טוקני קלט:", response.usage.input_tokens)
    print("טוקני פלט:", response.usage.output_tokens)
    history.append({"role": "assistant", "content": response.output_text})