from chatbot import chatBot
assistant = chatBot("groq")

msg1 = assistant.chat(
    "persona",
    task="return what I typed previously"
)
print(msg1)

print(assistant.chat(
    "persona",
    task="My name is Sai"
))

print(assistant.chat(
    "persona",
    task="What is my name?"
))