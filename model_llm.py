import requests

def ask_model(prompt):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "indian-leader",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload)
    return response.json()["response"]


if __name__ == "__main__":
    print("AI is ready. Type 'exit' to stop.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        reply = ask_model(user_input)
        print("\nAI:\n", reply)
        print("\n" + "-"*40 + "\n")