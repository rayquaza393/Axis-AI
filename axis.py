import requests
import json
from axis_memory import init_db, store_memory, recall_memory

init_db()

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "axis-ai"

def chat_with_axis(user_input):
    payload = {
        "model": MODEL,
        "prompt": user_input,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    if response.status_code == 200:
        result = response.json()
        return result["response"]
    else:
        return f"Error: {response.status_code} - {response.text}"

def main():
    print("Axis-AI Local Assistant (Mistral) — Type 'exit' to quit, 'recall <kw>' to search memory.")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            break
        elif user_input.lower().startswith("recall "):
            keyword = user_input[7:]
            results = recall_memory(keyword)
            for row in results:
                print(f"[{row[0]}]\nQ: {row[1]}\nA: {row[2]}\n")
            continue

        response = chat_with_axis(user_input)
        print(f"Axis: {response}")
        store_memory(user_input, response)


if __name__ == "__main__":
    main()
