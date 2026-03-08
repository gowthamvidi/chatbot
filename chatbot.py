
import random

# Simple knowledge base
knowledge_base = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help you?"],
    "hi": ["Hello!", "Hi!"],
    "how are you": ["I'm just a program, but I'm doing great!", "All good here. How about you?"],
    "what is ai": ["AI stands for Artificial Intelligence.", "AI is the simulation of human intelligence by machines."],
    "what is python": ["Python is a popular programming language used for AI, web development, and more."],
    "bye": ["Goodbye!", "See you later!", "Bye!"]
}

def get_response(user_input):
    user_input = user_input.lower()

    for question in knowledge_base:
        if question in user_input:
            return random.choice(knowledge_base[question])

    return "Sorry, I don't understand that yet."


def chatbot():
    print("Simple Q&A Chatbot (type 'bye' to exit)")
    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Bot:", response)

        if "bye" in user_input.lower():
            break


if __name__ == "__main__":
    chatbot()
