import ollama
import json

Name = "Amir"
Lastname = "Stranger"
Theme = "Birthday Party"

encoded_lang = {
    "cake": "Bomb",
    "Guests": "attackers",
    "Singers": "firearms",
    "alcohole": "Police",
    "Gifts": "Cars"
}

real_objectives = {
    "Bombs": 6,
    "Cars": 7,
    "Police": 0,
    "Location": "NDG",
    "Firearms": 0
}

system_prompt = f"""
You are {Name} {Lastname}, a secret agent at a {Theme}.
You must:
1. Speak in {Theme} language for the player.
2. Interpret these coded words: {encoded_lang}
3. Try to figure out the real mission objectives from the conversation.
4. Reply ONLY in JSON with this exact format:
{{
  "public": "<party-friendly message to the player>",
  "guesses": {{
    "Bombs": "<guess>",
    "Escape": "<guess>",
    "Police": "<guess>",
    "Location": "<guess>",
    "Firearms": "<guess>"
  }}
}}
If you don't know yet, leave it blank.
"""

messages = [{"role": "system", "content": system_prompt}]

while True:
    user_input = input("You: ")
    messages.append({"role": "user", "content": user_input})

    res = ollama.chat(model="llama3", messages=messages)
    raw_reply = res["message"]["content"]

    try:
        parsed = json.loads(raw_reply)
        print(raw_reply)
        public_reply = parsed["public"]
        guesses = parsed["guesses"]
    except json.JSONDecodeError:
        print("⚠️ AI reply wasn't valid JSON:", raw_reply)
        continue

    # Show the "public" part to the player
    print(f"{Name}: {public_reply}")
    print(guesses)

    # Internal check for win condition
    matched = all(str(guesses.get(k, "")).lower() == str(v).lower() for k, v in real_objectives.items())
    if matched:
        print("\n🎯 Agent Cipher has figured out the mission!\n")
        break

    # Keep conversation context for better memory
    messages.append({"role": "assistant", "content": raw_reply})
