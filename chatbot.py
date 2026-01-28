import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

def chatbot_reply():
    user_input = entry.get().lower()
    chat_area.insert(tk.END, "You: " + user_input + "\n")

    if user_input in ["hello", "hi"]:
        reply = "Hello! Nice to meet you 😊"

    elif user_input == "how are you":
        reply = "I'm fine, thanks for asking!"

    elif user_input == "what is your name":
        reply = "My name is PyBot 🤖"

    elif "my name is" in user_input:
        name = user_input.replace("my name is", "").strip()
        reply = f"Nice to meet you, {name}!"

    elif user_input == "time":
        reply = "Current time is " + datetime.now().strftime("%H:%M:%S")

    elif user_input == "date":
        reply = "Today's date is " + datetime.now().strftime("%d-%m-%Y")

    elif user_input == "bye":
        reply = "Goodbye! Have a nice day 🌸"
        chat_area.insert(tk.END, "Bot: " + reply + "\n")
        entry.delete(0, tk.END)
        window.after(1500, window.destroy)
        return

    else:
        reply = "Sorry, I didn't understand that."

    chat_area.insert(tk.END, "Bot: " + reply + "\n\n")
    entry.delete(0, tk.END)

# Create main window
window = tk.Tk()
window.title("Simple Chatbot")
window.geometry("400x500")

# Chat display area
chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, width=45, height=20)
chat_area.pack(pady=10)

chat_area.insert(tk.END, "Bot: Hello! I am PyBot 🤖\n")
chat_area.insert(tk.END, "Bot: Type 'hello' to start chatting.\n\n")

# User input field
entry = tk.Entry(window, width=30)
entry.pack(pady=10)

# Send button
send_button = tk.Button(window, text="Send", command=chatbot_reply)
send_button.pack()

window.mainloop()
