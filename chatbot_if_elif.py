msg=input("You: ")
msg=msg.lower()
msg=msg.strip()
if msg=="hello":
    print("Hi!")
elif msg=="how are you":
    print("I'm fine, thanks!")
elif msg=="bye":
    print("Goodbye!")
else:
    print("Sorry, I don't understand.")