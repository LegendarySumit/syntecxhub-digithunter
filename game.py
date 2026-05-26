import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os

# Cyberpunk Arcade Color Palette
COLORS = {
    "bg_primary": "#0b0f19",       # Deep space background
    "bg_secondary": "#171e30",     # Card background
    "accent_cyan": "#00f0ff",      # Cyan neon
    "accent_pink": "#ff007f",      # Pink neon
    "text_main": "#e2e8f0",        # Clean white text
    "text_muted": "#94a3b8",       # Muted gray text
    "success": "#39ff14",          # Neon green
}

def center_window(window: tk.Tk, width: int, height: int) -> None:
    window.update_idletasks()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = max((screen_width - width) // 2, 0)
    y = max((screen_height - height) // 2, 0)
    window.geometry(f"{width}x{height}+{x}+{y}")

class DigitHunterGame:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("🎯 DigitHunter - Code Cracker")
        self.root.resizable(False, False)
        self.root.configure(bg=COLORS["bg_primary"])
        center_window(self.root, 450, 520)

        # Game State Variables
        self.secret_number = 0
        self.attempts = 0
        self.best_score = None  # Tracks lowest attempts across sessions
        
        # Difficulty Configuration: (Min, Max, Label String)
        self.difficulty_settings = {
            "🟢 Easy (1-10)": (1, 10),
            "🟡 Medium (1-50)": (1, 50),
            "🔴 Hard (1-100)": (1, 100)
        }

        # Load best score from file
        self.load_best_score()
        
        self._configure_style()
        self._build_ui()
        self.start_new_game()

    def _configure_style(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")
        
        style.configure("TFrame", background=COLORS["bg_primary"])
        style.configure("Card.TFrame", background=COLORS["bg_secondary"])
        style.configure("TLabel", background=COLORS["bg_primary"], foreground=COLORS["text_main"], font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Courier New", 18, "bold"), foreground=COLORS["accent_cyan"], background=COLORS["bg_primary"])
        style.configure("Score.TLabel", font=("Segoe UI", 11, "bold"), foreground=COLORS["accent_pink"], background=COLORS["bg_primary"])
        
        # Combobox styling
        style.configure("TCombobox", fieldbackground=COLORS["bg_secondary"], foreground=COLORS["text_main"])
        
        # Action Buttons
        style.configure("Action.TButton", background=COLORS["accent_cyan"], foreground=COLORS["bg_primary"], font=("Segoe UI", 11, "bold"), borderwidth=0, padding=8)
        style.map("Action.TButton", background=[("active", COLORS["success"])])
        
        style.configure("Reset.TButton", background=COLORS["bg_secondary"], foreground=COLORS["text_muted"], font=("Segoe UI", 10), borderwidth=0, padding=6)
        style.map("Reset.TButton", background=[("active", COLORS["accent_pink"])], foreground=[("active", COLORS["bg_primary"])])

    def _build_ui(self) -> None:
        # Main Layout container
        main_container = ttk.Frame(self.root, padding=20)
        main_container.pack(fill="both", expand=True)

        # --- HEADER SECTION ---
        header_frame = ttk.Frame(main_container)
        header_frame.pack(fill="x", pady=(0, 15))
        
        ttk.Label(header_frame, text="⚡ DIGITHUNTER ⚡", style="Title.TLabel").pack(anchor="center")
        
        self.best_score_label = ttk.Label(header_frame, text="🏆 Best Score: --", style="Score.TLabel")
        self.best_score_label.pack(pady=(5, 0))

        # --- DIFFICULTY CONTROL ---
        diff_frame = ttk.Frame(main_container)
        diff_frame.pack(fill="x", pady=10)
        
        ttk.Label(diff_frame, text="Select Difficulty:", font=("Segoe UI", 10, "bold")).pack(side="left", padx=(0, 10))
        
        self.diff_var = tk.StringVar(value="🟢 Easy (1-10)")
        self.diff_box = ttk.Combobox(diff_frame, textvariable=self.diff_var, values=list(self.difficulty_settings.keys()), state="readonly", width=18)
        self.diff_box.pack(side="left")
        self.diff_box.bind("<<ComboboxSelected>>", lambda e: self.start_new_game())

        # --- INTERACTIVE GAME CARD ---
        self.card = ttk.Frame(main_container, style="Card.TFrame", padding=20)
        self.card.pack(fill="both", expand=True, pady=15)

        self.instruction_label = tk.Label(self.card, text="", font=("Segoe UI", 12), bg=COLORS["bg_secondary"], fg=COLORS["text_main"], wraplength=350)
        self.instruction_label.pack(pady=(10, 15))

        # Guess Input Box
        self.guess_entry = tk.Entry(self.card, font=("Courier New", 24, "bold"), bg=COLORS["bg_primary"], fg=COLORS["accent_cyan"], justify="center", insertbackground="white", width=6, bd=2, relief="flat")
        self.guess_entry.pack(pady=5)
        self.guess_entry.bind("<Return>", lambda e: self.process_guess())
        self.guess_entry.focus_set()

        # Submit Button
        self.submit_btn = ttk.Button(self.card, text="Submit Guess", style="Action.TButton", command=self.process_guess)
        self.submit_btn.pack(pady=15, fill="x")

        # Dynamic Context Feedback Display
        self.feedback_label = tk.Label(self.card, text="Make your first move!", font=("Segoe UI", 13, "bold"), bg=COLORS["bg_secondary"], fg=COLORS["text_muted"])
        self.feedback_label.pack(pady=10)

        # --- FOOTER SECTION ---
        footer_frame = ttk.Frame(main_container)
        footer_frame.pack(fill="x", pady=(10, 0))

        self.attempt_label = ttk.Label(footer_frame, text="Attempts: 0", font=("Segoe UI", 11))
        self.attempt_label.pack(side="left")

        self.replay_btn = ttk.Button(footer_frame, text="🔄 Restart Game", style="Reset.TButton", command=self.start_new_game)
        self.replay_btn.pack(side="right")

    def start_new_game(self) -> None:
        """Resets the core game loop and generates a fresh target value."""
        selected_diff = self.diff_var.get()
        self.min_val, self.max_val = self.difficulty_settings[selected_diff]
        
        # Core Concept: Random module usage
        self.secret_number = random.randint(self.min_val, self.max_val)
        self.attempts = 0
        
        # UI Element Adjustments
        self.instruction_label.config(text=f"I have hidden a digit between {self.min_val} and {self.max_val}.\nCan you hunt it down?")
        self.feedback_label.config(text="System ready. Enter a guess!", fg=COLORS["text_muted"])
        self.attempt_label.config(text="Attempts: 0")
        
        self.guess_entry.config(state="normal")
        self.guess_entry.delete(0, tk.END)
        self.submit_btn.config(state="normal")
        self.guess_entry.focus_set()

    def process_guess(self) -> None:
        """Applies conditional logic structures to validate inputs and route scores."""
        raw_input = self.guess_entry.get().strip()
        
        # Exception Handling / Input Validation
        if not raw_input.isdigit():
            messagebox.showwarning("Invalid Action", "Please input a valid, whole integer!")
            self.guess_entry.delete(0, tk.END)
            return

        guess = int(raw_input)
        self.attempts += 1
        self.attempt_label.config(text=f"Attempts: {self.attempts}")

        # Core Concept: Conditionals
        if guess == self.secret_number:
            self.handle_win()
        elif guess < self.secret_number:
            self.feedback_label.config(text="TOO LOW! 📈 Try going higher.", fg=COLORS["accent_cyan"])
            self.guess_entry.delete(0, tk.END)
        else:
            self.feedback_label.config(text="TOO HIGH! 📉 Try going lower.", fg=COLORS["accent_pink"])
            self.guess_entry.delete(0, tk.END)

    def handle_win(self) -> None:
        """Resolves winning state parameters and records score thresholds."""
        self.feedback_label.config(text=f"🎉 HUNTED! The digit was {self.secret_number}!", fg=COLORS["success"])
        self.guess_entry.config(state="disabled")
        self.submit_btn.config(state="disabled")

        # Session High Score update routine
        if self.best_score is None or self.attempts < self.best_score:
            self.best_score = self.attempts
            self.best_score_label.config(text=f"🏆 Best Score: {self.best_score} attempts")
            self.save_best_score()
            messagebox.showinfo("New Record!", f"Incredible! You hunted the digit in {self.attempts} attempts!\nThat's a new personal record!")
        else:
            messagebox.showinfo("Victory!", f"You found the digit in {self.attempts} attempts.")

    def load_best_score(self) -> None:
        """Load best score from best_score.json file"""
        if os.path.exists("best_score.json"):
            try:
                with open("best_score.json", "r") as f:
                    data = json.load(f)
                    self.best_score = data.get("best_score")
            except Exception as e:
                print(f"Error loading best score: {e}")
                self.best_score = None

    def save_best_score(self) -> None:
        """Save best score to best_score.json file"""
        try:
            with open("best_score.json", "w") as f:
                json.dump({"best_score": self.best_score}, f)
        except Exception as e:
            print(f"Error saving best score: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = DigitHunterGame(root)
    root.mainloop()
