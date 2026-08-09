import tkinter as tk
from chatbot import get_response

class ChatbotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rule-Based Chatbot")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        title = tk.Label(
            root, text="Rule-Based Chatbot",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=(15, 8))

        subtitle = tk.Label(
            root, text="Type a message and the chatbot will respond.",
            font=("Arial", 10)
        )
        subtitle.pack()

        self.chat_area = tk.Text(
            root, width=68, height=19,
            font=("Arial", 11), state="disabled",
            wrap="word"
        )
        self.chat_area.pack(padx=15, pady=12)

        input_frame = tk.Frame(root)
        input_frame.pack(fill="x", padx=15)

        self.entry = tk.Entry(input_frame, font=("Arial", 11))
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.entry.bind("<Return>", lambda event: self.send_message())

        send_button = tk.Button(
            input_frame, text="Send",
            command=self.send_message,
            font=("Arial", 10, "bold")
        )
        send_button.pack(side="right")

        clear_button = tk.Button(
            root, text="Clear Chat",
            command=self.clear_chat
        )
        clear_button.pack(pady=12)

        self.add_message("Bot", "Hello! I am a rule-based chatbot. How can I help you?")

    def add_message(self, sender, message):
        self.chat_area.config(state="normal")
        self.chat_area.insert(tk.END, f"{sender}: {message}\n\n")
        self.chat_area.config(state="disabled")
        self.chat_area.see(tk.END)

    def send_message(self):
        user_text = self.entry.get().strip()
        if not user_text:
            return

        self.add_message("You", user_text)
        response = get_response(user_text)
        self.add_message("Bot", response)
        self.entry.delete(0, tk.END)

    def clear_chat(self):
        self.chat_area.config(state="normal")
        self.chat_area.delete("1.0", tk.END)
        self.chat_area.config(state="disabled")
        self.add_message("Bot", "Chat cleared. How can I help you?")

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatbotApp(root)
    root.mainloop()
