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