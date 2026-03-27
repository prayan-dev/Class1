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
print("Do you want to do a quiz(yes/no)?")
def quiz():
    quiz=input().lower()
    if quiz == 'yes':
        q1=input("How many planets are in the solar system?")
        if q1 == "8":
            print("Correct!")
        else:
            print("Wrong!")
        q2=input("What is the biggest land animal in the world?").lower()
        if q2 == "elephant":
            print("Correct!")
        else:
            print("Wrong")
        q3=input("What contry is the Taj Mahal in?").lower()
        if q3 == "india":
            print("Correct!")
            print(f"Quiz over! Bye then{name}")
        else:
            print("Wrong")
    if quiz =='no':
        print(f"No? Okay bye then{name}!")        
quiz()