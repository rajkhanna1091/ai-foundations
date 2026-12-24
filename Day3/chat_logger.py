import json
import os

HISTORY_FILE = "chat_history.json"

# 1. Load existing history if the file already exists
if os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "r") as f:
        chat_history = json.load(f)
    print(f"Loaded {len(chat_history)} previous messages.\n")
else:
    chat_history = []
    print("Starting a fresh conversation.\n")

print("=== Persistent AI Chat Logger (/history, /clear, /exit) ===\n")

while True:
    user_input = input("You: ").strip()
    if not user_input:
        continue

    command = user_input.lower()

    if command == "/exit":
        print("Bot: Chat saved. Goodbye!")
        break
    elif command == "/history":
        if not chat_history:
            print("Bot: No messages recorded yet.")
        else:
            for msg in chat_history:
                print(f"  {msg['role'].capitalize()}: {msg['content']}")
        continue
    elif command == "/clear":
        chat_history = []
        with open(HISTORY_FILE, "w") as f:
            json.dump(chat_history, f, indent=2)
        print("Bot: History cleared.")
        continue

    # 2. Placeholder reply (you will connect a live LLM here on Day 5)
    bot_reply = f"I recorded your message: '{user_input}'"
    print(f"Bot: {bot_reply}")

    # 3. Append both turns to the list
    chat_history.append({"role": "user", "content": user_input})
    chat_history.append({"role": "assistant", "content": bot_reply})

    # 4. Save immediately to JSON
    with open(HISTORY_FILE, "w") as f:
        json.dump(chat_history, f, indent=2)
