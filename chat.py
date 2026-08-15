import ollama

MODEL = "llama3.2:3b"
messages = []

while True:
    user = input("You: ").strip()
    if user.lower() in {"exit", "quit"}:
        break
    messages.append({"role": "user", "content": user})
    reply = ollama.chat(model=MODEL, messages=messages)
    text = reply["message"]["content"]
    print(f"Bot: {text}\n")
    messages.append({"role": "assistant", "content": text})