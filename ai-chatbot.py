responses ={
    'hi':'hello there!',
    'how are you': "i'm doing well great, thanks",
    'bye':'goodbye ceo'
}
user = input("you: ").lower()
print("bot:",responses.get(user, "i don't understand that. "))