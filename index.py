import random

print("Tell me something about yourself.")
print("You can type \"Goodbye\" at anytime to quit.\n")

user_text = input()

responses = [
    "Please explain further.",
    "Why do you say: \"" + user_text + "\"?",
    "What else can you share?",
    "That's interesting! How did you get into that?",
    "I bet there's a great story behind that. Want to share?",
    "If you could change one thing about your day, what would it be?",
    "Who inspires you the most, and why?",
    "What’s your favorite thing to do when you’re not busy?",
    "Have you learned anything new lately?",
    "If you could travel anywhere right now, where would you go?",
    "What’s the best advice you’ve ever received?",
    "Is there a skill you wish you had?",
    "Tell me about a challenge you overcame.",
    "Do you have a favorite movie or game?",
    "If you could have any superpower, what would it be?",
    "What’s something that always makes you smile?",
    "Uh-oh, something went wrong. Try again."
]

while user_text != "Goodbye":
    random_num = random.randint(0, len(responses) - 1)
    print("\n" + responses[random_num] + "\n")
    user_text = input()

print("It was nice talking with you. Goodbye.\n")