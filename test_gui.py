import customtkinter as ctk

app = ctk.CTk()
app.geometry("300x200")
app.title("Test")

label = ctk.CTkLabel(app, text="CustomTkinter Works!")
label.pack(pady=20)

app.mainloop()
