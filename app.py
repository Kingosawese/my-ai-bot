print("AI Bot Started!")

while True:
    user = input("You: ")

    if user.lower() == "bye":
        print("Bot: Goodbye!")
        break

    elif "hello" in user.lower():
        print("Bot: Hello there!")

    else:
        print("Bot: I am learning!")
