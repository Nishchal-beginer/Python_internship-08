print("🤖 Hello! I am ChatBot. Type 'bye' to end the conversation.")
print("--------------------------------------------")

while True:
    user_input = input("You: ").lower()  # convert to lowercase for easier matching

    if user_input in ["hi", "hello"]:
        print("Bot: Hello! How can I help you today?")
    
    elif user_input in ["how are you", "how are you?"]:
        print("Bot: I'm just a program, but I'm functioning perfectly! 😄")
    
    elif user_input in ["what is your name", "name?"]:
        print("Bot: I'm a simple rule-based chatbot written in Python.")

    elif user_input in["what else can you do"]:
        print("Bot:I can make you to steer at the screen continuousy..............................................................................................................................................................................................................................................................................")

    elif "time" in user_input:
        print("Bot: You can check on right bottom corner and  I know every moment is a good one to learn Python! 🕒")

    elif "python" in user_input:
        print("Bot: Python is amazing! Great choice for developing chatbots 🐍")

    elif user_input in ["bye","bie"]:
        print("Bot: Goodbye! Have a great day 😊")
        break
    
    else:
        print("Bot: Sorry, I didn't understand that. Try asking something else!")
