while True:
    user = input("You: ").lower()

    if user == "hi":
        print("Bot: Hello!")

    elif user == "hello":
        print("Bot: Hi!")

    elif user == "how are you":
        print("Bot: I am fine.")

    elif user == "your name":
        print("Bot: I am a Rule-Based Chatbot.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "college":
        print("Bot: I help students with programming.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "who created you":
        print("Bot: I was created using Python.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")