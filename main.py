print('Hello, I am Bot. What is your Name? :')
name = input()
print(f"Hi, Nice to meet you {name}!")

#Ask a question
print("How are you feeling today? [good/bad/neutral] : ")
mood = input().lower()

if mood == "good":
    print("I'm glad to hear that!")
elif mood == "bad":
    print("I'm sorry to hear. Hope things will be better soon")
else:
    print("I see. sometime it's hard to put feeling in words")

#End of convo
print(f"It was nice talking to you {name}. Goodbye!")