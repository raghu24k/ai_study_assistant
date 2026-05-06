import customtkinter as ctk
import google.generativeai as genai
from config import API_KEY

# Configure Gemini
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")

# App setup
ctk.set_appearance_mode("dark")

root = ctk.CTk()
root.title("AI Study Assistant")
root.geometry("700x500")

# Function to ask AI
def ask_ai():
    question = entry.get()

    if question.strip() == "":
        return

    response = model.generate_content(question)

    chat_box.insert("end", f"\nYou: {question}\n")
    chat_box.insert("end", f"AI: {response.text}\n")

    entry.delete(0, "end")

# Title
title = ctk.CTkLabel(
    root,
    text="AI Study Assistant",
    font=("Arial", 28)
)
title.pack(pady=20)

# Chat area
chat_box = ctk.CTkTextbox(root, width=600, height=300)
chat_box.pack(pady=20)

# Input
entry = ctk.CTkEntry(root, width=500, height=40)
entry.pack(pady=10)

# Button
ask_button = ctk.CTkButton(
    root,
    text="Ask AI",
    command=ask_ai
)
ask_button.pack(pady=10)

root.mainloop()