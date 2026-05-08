from dotenv import load_dotenv
import os
from groq import Groq
    
load_dotenv()#loading the envfile to get api key

client=Groq(api_key= os.getenv("GROQ_API_KEY"))#creating a dotenv file to save the api key
print("\nChatbot:WELCOME MATE!!")

while True:
    user_input=input("YOU: ")
    if user_input.lower() in ["quit","exit","bye"]:
        print("\nChatbot:GOODBYE MATE!!")
        break
    print("Chatbot:",end="",flush=True)

    stream=client.chat.completions.create(   #creating a request here in chat feature and compleded replay .
        model="llama-3.3-70b-versatile",
        messages=[
            {"role":"system","content":"You are a friendly AI friend called MateBot. Talk casually, warmly, and naturally like a close friend. Use simple words, emojis sometimes, and avoid formal robotic replies."},# you are just giving the model an advice before starting the conversation ,( no need of this line)
            {"role":"user","content":user_input}
        ],
        stream=True #Take each chunk not wait for all to fill up
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content,end="",flush=True)
    print()#new line 