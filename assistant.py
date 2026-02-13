import datetime
import random

memory = []

print("🔥 Kimson AI Activated.")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("AI: Stay sharp 😎")
        break

    elif "time" in user_input:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        print(f"AI: The time is {now}. Time waits for no one.")

    elif "your name" in user_input or "who are you" in user_input:
        print("AI: I'm Kimson AI — built different 💪")

    elif "who am i" in user_input:
        print("AI: You are Sonk Kimson, the creator of this AI system 🔥")

    elif "remember" in user_input:
        parts = user_input.split("remember", 1)
        if len(parts) > 1 and parts[1].strip() != "":
            fact = parts[1].strip()
            memory.append(fact)
            print("AI: Got it. Locked in my brain 🧠")
        else:
            print("AI: Tell me what to remember.")

    elif "what do you remember" in user_input:
        if memory:
            print("AI Memory:")
            for item in memory:
                print("-", item)
        else:
            print("AI: My memory is empty... for now.")

    elif "motivate me" in user_input:
        quotes = [
            "Discipline beats motivation.",
            "Start now. Not tomorrow.",
            "You are building something powerful.",
            "Small steps every day = big results."
        ]
        print("AI:", random.choice(quotes))

    else:
        responses = [
            "Interesting... tell me more.",
            "Hmm 🤔 I’m thinking...",
            "You’re evolving. I like that.",
            "That’s something to consider."
        ]
        print("AI:", random.choice(responses))
