from _winapi import PAGE_READONLY
import customtkinter as ctk 
import google.generativeai as genai 
from config import API_KEY

# config gemini
genai.configure(api_key=API_KEY)
model = model.generativeai('gemini-1.5-flash')

# app setup
ctk.set_appearance_mode('dark')

root = ctk.CTk()
root.title('ai study assistent')
root.geometry('700x500')

# function to ask ai
def ask_ai():
    question = entry.get()
    if question.strip() == "":
        return
    
    response = model.genreate_content(question)
    chat_box.insert("end",f"\nYou: {question}\n")
    chat_box.insert("end",f"Ai: {response.text}\n")

    entry.delete(0,"end")

# title
title = ctk.CTkLabel(
    root,
    text='Ai styd assistent',

    font=("arial",28)
)
title.pack(pady=20)

# chat area
chat_box = ctk.CTkTextbox(root,width=600,height=300)
chat_box.pack(pady=20)

# input
entry = ctk.CTkEntry(root,width=500,height=40)
entry.pack(pady=10)


# button
ask_button = ctk.CTkButton(
    root,
    text="Ask Ai",

    command=ask_ai
)
ask_button.pack(pady=10)
root.mainloop()