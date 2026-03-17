import tkinter as tk
from tkinter import font, messagebox
import os
import threading
import time
from PIL import Image, ImageTk
from streak_bot import StreakBot
from tracker import load_state, update_streak

class StreakDashboard:
    def __init__(self, root):
        self.root = root
        self.bot = StreakBot()
        self.state = load_state()
        
        # Window Setup
        self.root.title("STREAKBOT | Daily Mission")
        self.root.geometry("400x700")
        self.root.overrideredirect(True)
        self.root.attributes("-alpha", 0.95)
        self.root.attributes("-topmost", True)
        self.root.config(bg="#050505")
        
        # Drag State
        self.x = 0
        self.y = 0
        
        # Colors
        self.COLOR_BG = "#050505"
        self.COLOR_ACCENT = "#39d353" # GitHub Green
        self.COLOR_TEXT = "#ffffff"
        self.COLOR_DIM = "#8b949e"
        self.COLOR_CARD = "#0d1117"
        
        # Load Logo
        self.logo_img = None
        try:
            img = Image.open("streak_logo.png")
            img = img.resize((120, 120), Image.Resampling.LANCZOS)
            self.logo_img = ImageTk.PhotoImage(img)
        except:
            pass
            
        self.setup_ui()
        
        # Bind Movement
        self.root.bind("<Button-1>", self.start_move)
        self.root.bind("<B1-Motion>", self.do_move)
        
        # Initial Message
        self.display_bot_message(self.bot.get_response())

    def setup_ui(self):
        # Header
        header = tk.Frame(self.root, bg=self.COLOR_BG, pady=10)
        header.pack(fill=tk.X)
        
        close_btn = tk.Button(header, text="✕", command=self.root.quit, 
                               bg=self.COLOR_BG, fg=self.COLOR_DIM, font=("Arial", 12, "bold"),
                               relief=tk.FLAT, bd=0, activebackground="#e94560")
        close_btn.place(relx=1.0, x=-15, y=5, anchor=tk.NE)

        if self.logo_img:
            tk.Label(header, image=self.logo_img, bg=self.COLOR_BG).pack()
        
        tk.Label(header, text="STREAKBOT", font=("Segoe UI", 18, "bold"), fg=self.COLOR_ACCENT, bg=self.COLOR_BG).pack()
        
        # Streak Card
        self.streak_card = tk.Frame(self.root, bg=self.COLOR_CARD, padx=20, pady=15, highlightthickness=1, highlightbackground=self.COLOR_ACCENT)
        self.streak_card.pack(fill=tk.X, padx=20, pady=10)
        
        self.streak_num = tk.Label(self.streak_card, text=str(self.state["current_streak"]), font=("Segoe UI", 48, "bold"), fg=self.COLOR_ACCENT, bg=self.COLOR_CARD)
        self.streak_num.pack()
        tk.Label(self.streak_card, text="DAY STREAK", font=("Segoe UI", 8, "bold"), fg=self.COLOR_DIM, bg=self.COLOR_CARD).pack()
        
        # Chat History
        self.chat_frame = tk.Frame(self.root, bg=self.COLOR_BG)
        self.chat_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=5)
        
        self.chat_display = tk.Text(self.chat_frame, bg="#000000", fg=self.COLOR_TEXT, font=("Segoe UI", 10), 
                                   padx=15, pady=15, relief=tk.FLAT, wrap=tk.WORD, state=tk.DISABLED)
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Input Area
        input_frame = tk.Frame(self.root, bg=self.COLOR_BG, pady=15, padx=20)
        input_frame.pack(fill=tk.X)
        
        self.entry = tk.Entry(input_frame, bg="#161b22", fg="white", font=("Segoe UI", 10), 
                             relief=tk.FLAT, insertbackground="white")
        self.entry.pack(fill=tk.X, side=tk.LEFT, expand=True, ipady=8, padx=(0, 10))
        self.entry.bind("<Return>", lambda e: self.send_message())
        
        send_btn = tk.Button(input_frame, text="➤", command=self.send_message, 
                            bg=self.COLOR_ACCENT, fg="black", font=("Arial", 10, "bold"),
                            relief=tk.FLAT, padx=15, pady=5)
        send_btn.pack(side=tk.RIGHT)

    def display_bot_message(self, text):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, f"\nSTREAKBOT:\n", "bot_tag")
        self.chat_display.insert(tk.END, f"{text}\n")
        self.chat_display.tag_config("bot_tag", foreground=self.COLOR_ACCENT, font=("Segoe UI", 9, "bold"))
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)

    def display_user_message(self, text):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, f"\nYOU:\n", "user_tag")
        self.chat_display.insert(tk.END, f"{text}\n")
        self.chat_display.tag_config("user_tag", foreground=self.COLOR_DIM, font=("Segoe UI", 9, "bold"))
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)

    def send_message(self):
        text = self.entry.get()
        if not text: return
        self.entry.delete(0, tk.END)
        
        self.display_user_message(text)
        
        response = self.bot.get_response(text)
        self.display_bot_message(response)
        
        # Update streak number in UI
        self.state = load_state()
        self.streak_num.config(text=str(self.state["current_streak"]))

    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

if __name__ == "__main__":
    root = tk.Tk()
    app = StreakDashboard(root)
    root.mainloop()
