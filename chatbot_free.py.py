from openai import OpenAI

# Reads your key from the GROQ_API_KEY environment variable key
import os

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",  # Groq's free API address
    api_key=os.environ["GROQ_API_KEY"],
)

# If you get a "model not found" error, check Groq's model list and change this
MODEL = "openai/gpt-oss-120b"

# This tells the chatbot who it is. Change it to make your own bot!
SYSTEM_PROMPT = (
    "You are StudyBuddy, a friendly study helper for college students. "
    "Explain things simply, use short examples, and keep answers brief."
)

# The full conversation is stored here so the bot remembers earlier messages
history = [{"role": "system", "content": SYSTEM_PROMPT}]

print("StudyBuddy is ready! Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ("quit", "exit"):
        print("Bye!")
        break
    if not user_input:
        continue

    history.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=history,
            max_tokens=500,
        )
        reply = response.choices[0].message.content
    except Exception as error:
        print(f"Something went wrong: {error}\n")
        history.pop()  # remove the message that failed
        continue

    history.append({"role": "assistant", "content": reply})
    print(f"\nBot: {reply}\n")
