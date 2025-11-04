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

print("What is your favourite sport? (cricket/basketball/football) : ")
mood=input().lower()

if mood=="cricket":
    print("Good choice")
elif mood=="basketball":
    print("Good choice")
elif mood=="football":
    print("Good choice")
else:
    print("A different one? Very interesting.")

year=int(input("What year were you born in? "))
age=2025-year
print(f"So you are {age} years old?")

print(f"It was nice chatting with you {name}. Goodbye!")
