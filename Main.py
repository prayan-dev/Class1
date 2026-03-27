print("Hello i am AI bot, What is your name")
name=input()
print(f"Nice to meet you{name}")
print(f"How are you feeling today?(Good/Bad)")
mood = input().lower()
if mood == "good":
    print("I am glad to hear that")
elif mood == "bad":
    print("I am sorry to hear that, hope things get better soon ")
else:
    print("I see its hard to put feeling into words")
print(f"It was nice chatting with you,{name} Goodbye ")