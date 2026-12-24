command = "/help"

if command == "/exit":
    print("Closing session...")
elif command == "/help":
    print("Commands: /help, /clear, /stats, /exit")
elif command == "/clear":
    print("Chat history cleared.")
else:
    print("Sending prompt to AI...")
