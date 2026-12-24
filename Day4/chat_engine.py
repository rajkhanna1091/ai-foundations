# chat_engine.py
from chat_utils import clean_input, format_message, load_history, save_history

HISTORY_FILE = "chat_history.json"

def show_history(history):
    """Prints all saved messages in a readable format."""
    if not history:
        print("Bot: No messages recorded yet.")
        return
    for msg in history:
        role = msg.get("role", "unknown").capitalize()
        content = msg.get("content", "")
        print(f"  {role}: {content}")

def get_bot_reply(user_message):
    """Placeholder for the live LLM API call you will connect on Day 5."""
    return f"I recorded your message: '{user_message}'"

def run_chat():
    chat_history = load_history(HISTORY_FILE)
    print(f"Loaded {len(chat_history)} previous messages.")
    print("=== Crash-Proof AI Chat Engine (/history, /clear, /exit) ===\n")

    while True:
        user_input = clean_input(input("You: "))
        if not user_input:
            continue

        command = user_input.lower()

        if command == "/exit":
            print("Bot: Session saved. Goodbye!")
            break
        elif command == "/history":
            show_history(chat_history)
            continue
        elif command == "/clear":
            chat_history = []
            save_history(HISTORY_FILE, chat_history)
            print("Bot: History cleared.")
            continue

        bot_reply = get_bot_reply(user_input)
        print(f"Bot: {bot_reply}")

        chat_history.append(format_message("user", user_input))
        chat_history.append(format_message("assistant", bot_reply))
        save_history(HISTORY_FILE, chat_history)

if __name__ == "__main__":
    run_chat()
