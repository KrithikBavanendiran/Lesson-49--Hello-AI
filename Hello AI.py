print("Hello! I am AI Bot. What's your name? : ")
name=input()
print(f"Nice to meet you, {name}!")

print("How are you feeling today? (good/bad) : ")
mood=input().lower()

if mood=="good":
    print("I'm glad to hear it.")
elif mood=="bad":
    print("I'm sorry to hear that. Hope things get better soon.")
else:
    print("I see. Sometimes it's hard to put feelings into words.")

print(f"It was nice cahtting with you {name}. Goodbye!")