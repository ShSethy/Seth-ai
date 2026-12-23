import time
import random
import json

length = random.randint(1, 20)
wait_total = 0

start_words = ["hello", "hi", "who", "why", "should", "verity", "what"]

words = ["Hello", "no", "I", "can't", "code", "so", "stop", "hoping", "that",
"goes", "against", "my", "guidelines", "fortnite", "you", "can", "find", "minecraft",
"step", "by", "tutorial", "tutorials", "horse", "feel", "Yes", "Jarona", "marker",
"Kimo", "Skymon", "Justin", "Seth", "Moth", "Poke", "bunnypudding", "pepsi", "fembot", 
"Justincrime", "Kittymeow13"]

## Start all the code here dumbfuck not above (except if its Variables or lists smh) ##

print("Hello User, Welcome to Seth ai\n")

while True:

    sentence = input("Please write your message: ")

    time.sleep(2)

    response_parts = []

    if any(w in sentence.lower() for w in start_words):
        if "hello" in sentence.lower() or "hi" in sentence.lower():
            prefix = "Hello! "
        elif "who" in sentence.lower():
            prefix = "I am "
        elif "why" in sentence.lower():
            prefix = "Why? Because "
        elif "should" in sentence.lower():
            prefix = "In my opinion... "
        elif "verity" in sentence.lower():
            prefix = "First off, fuck you, 2nd of all, "
        elif "what" in sentence.lower():
            prefix = "idk, BUT "
        else:
            prefix = ""

        if prefix:
            print(prefix, end="", flush=True)
            response_parts.append(prefix.strip())

    for i in range(length):
        word = random.choice(words)
        response_parts.append(word)
        end = " " if i < length - 1 else "\n"
        print(word, end=end, flush=True)
        wait = random.uniform(0.05, 0.3)
        wait_total += wait
        time.sleep(wait)

    print(f"Finished in {wait_total}s\n")

    generated_text = " ".join(response_parts)
    message_user_ai = {
        "prompt": sentence,
        "response": generated_text,
        "wait_total": wait_total,
    }

    with open("messages.json", "w", encoding="utf-8") as f:
        json.dump(message_user_ai, f, indent=2)