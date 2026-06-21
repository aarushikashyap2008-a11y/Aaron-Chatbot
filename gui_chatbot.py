
import tkinter as tk
from tkinter import scrolledtext,messagebox
from datetime import datetime
from tkinter import PhotoImage

from chatbot import get_response

#functions
def current_time():
    return datetime.now().strftime("%H:%M")
def save_history():
    content=chat_area.get("1.0",tkEND)
    with open ("chat_history.txt","w",encoding="utf-8")as file:
        file.write(content)
        messagebox.showinfo("Saved","Chat history saved successfully!")
def clear_chat():
    chat_area.config(state=tk.NORMAL)
    chat_area.delete("1.0",tk.END)
    chat_area.config(state=tk.DISABLED)
def view_history():
    try:
        with open("chat_history.txt","r",encoding="utf-8")as file:
            history=file.read()
        chat_area.config(state=tk.NORMAL)
        chat_area.delete("1.0",tk.END)
        chat_area.insert(tk.END,"CHAT HISTORY\n\n")
        chat_area.insert(tk.END,history)
        chat_area.config(state=tk.DISABLED)
    except FileNotFoundError:
        chat_area.config(state=tk.NORMAL)
        chat_area.insert(tk.END,"\nNo ChatHistory found.\n")
        chat_area.config(state=tk.DISABLED)
def save_chat():
    with open("chat_history.txt","w",encoding="utf-8")as file:
        file.write(chat_area.get("1.0",tk.END))


def send_message():

    user_message = entry.get().strip()

    if user_message == "":
        return

    chat_area.config(state=tk.NORMAL)

    chat_area.insert(
        tk.END,
        "["+ current_time()+"]You:   "+ user_message +"\n",
        "user"
    )

    bot_response = get_response(user_message)

    chat_area.insert(
        tk.END,
        "["+current_time()+"]Aaron:  "+ bot_response+"\n\n",
        "bot"
    )

    chat_area.config(state=tk.DISABLED)

    chat_area.see(tk.END)

    entry.delete(0, tk.END)
#MAIN WINDOW

root = tk.Tk()

root.title("Aaron AI Chatbot")

root.geometry("1280x720")
root.config(bg="#1e1e1e")

#logo=tk.PhotoImage(file="aaron_logo.png")
#logo=logo.subsample(8,8)
#logo_label=tk.Label(
    #root,
    #image=logo,
    #bg="#1e1e1e"
#)
#logo_label.pack(pady=5)

#HEADER
header=tk.Label(root,text="🤖 Aaron AI Assistant",bg="#1e1e1e",fg="cyan",font=("Segoe UI",20,"bold"))
header.pack(pady=10)
#CHAT AREA

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Segoe UI", 12),
    bg="#252526",
    fg="white",
    insertbackground="white"
)

chat_area.pack(
    padx=10,
    pady=10,
    fill=tk.BOTH,
    expand=True
)
chat_area.tag_config("user",foreground="#4FC3F7")
chat_area.tag_config("bot",foreground="#7CFC00")
chat_area.insert(tk.END,"Aaron:Hello! I am Aaron AI Assistant.\n\n")
chat_area.config(state=tk.DISABLED)
#INPUT FRAME
bottom_frame=tk.Frame(root,bg="#1e1e1e")
bottom_frame.pack(fill=tk.X,padx=10,pady=10)

entry = tk.Entry(
    bottom_frame,
    font=("Segoe UI", 12),
    bg="#2d2d30",
    fg="white",
    insertbackground="white"
)

entry.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    padx=(0,10)
    
)

send_button = tk.Button(
    bottom_frame,
    text="Send",
    command=send_message,
    bg="#007ACC",
    fg="white",
    font=("Segoe UI",11,"bold")
)

send_button.pack(side=tk.LEFT)
#EXTRA BUTTONS
button_frame=tk.Frame(
    root,
    bg="#1e1e1e"
)
button_frame.pack(pady=5)
clear_btn=tk.Button(
    button_frame,
    text="Clear Chat",
    command=clear_chat,
    bg="#C62828",
    fg="white"
)
clear_btn.pack(side=tk.LEFT,padx=10)

save_btn=tk.Button(
    button_frame,
    text="Save History",
    command=save_history,
    bg="#2E7D32",
    fg="white"
)
save_btn.pack(side=tk.LEFT,padx=10)

history_button=tk.Button(
    button_frame,
    text="History",
    command=view_history,
    bg="#444444",
    fg="white",
    font=("Arial",10,"bold")
)
history_button.pack(side=tk.LEFT,padx=5)

save_button = tk.Button(
    button_frame,
    text="💾 Save Chat",
    command=save_chat,
    bg="#444444",
    fg="white",
    font=("Arial", 10, "bold")
)

save_button.pack(side=tk.LEFT, padx=5)
#ENTRY KEY

entry.bind(
    "<Return>",
    lambda event: send_message()
)

root.mainloop()


