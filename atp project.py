import secrets
import string
import tkinter as tk


# Keep track of generated passwordsto ensure 100% uniqueness
generated_history = set()

#  words  for passphrase generation
WORDS = [
    "apple", "battery", "camel", "doctor", "eagle", "forest", "guitar", "horse", 
    "iron", "jacket", "kestrel", "lantern", "magnet", "nexus", "orbit", "planet", 
    "quartz", "radar", "shadow", "timber", "vortex", "whisper", "xenon", "zephyr"
]

def generate_passphrase(num_words):
    """creates a unique passphrase using  secret module"""
    selected_words = [secrets.choice(WORDS) for _ in range(num_words)]
    selected_words[0] = selected_words[0].capitalize()
    return "-".join(selected_words) + str(secrets.randbelow(90) + 10)

def generate_pronounceable(length):
    """Alternates consonants and vowels """
    consonants = "bcdfghjklmnpqrstvwxyz"
    vowels = "aeiou"
    password = []
    
    for i in range(length):
        pool = consonants if i % 2 == 0 else vowels
        char = secrets.choice(pool)
        password.append(char.upper() if i == 0 else char)
        
    return "".join(password)

def generate_standard(length):
    """creates random character password."""
    char_pool = string.ascii_letters + string.digits + "!@#$%^&*()_+-="
    return "".join(secrets.choice(char_pool) for _ in range(length))

def create_password():
    mode = mode_var.get()
    length = int(length_scale.get())
    
    # Keep generating until we find one that hasn't been made 
    while True:
        if mode == "Passphrase":
            word_count = max(3, min(6, length // 4))
            result = generate_passphrase(word_count)
        elif mode == "Pronounceable":
            result = generate_pronounceable(length)
        else:
            result = generate_standard(length)
            
        # Check if it's already in our history
        if result not in generated_history:
            generated_history.add(result)
            break
        
    output_entry.delete(0, tk.END)
    output_entry.insert(0, result)
    status_label.config(text="")

def copy_text():
    pwd = output_entry.get()
    if pwd:
        root.clipboard_clear()
        root.clipboard_append(pwd)
        status_label.config(text="[ COPIED TO CLIPBOARD ]", fg=NEON_GREEN)

# --- UI Setup ---
root = tk.Tk()
root.title("CyberGen v1.2 (Unique Session Guard)")
root.geometry("420x450")
root.configure(bg="#121212")

# Custom Colors
BG_DARK = "#121212"
NEON_GREEN = "#00FF66"
TEXT_WHITE = "#FFFFFF"
PANEL_BG = "#1E1E1E"

# Title Header
tk.Label(
    root, 
    text="NEURAL PASSWORD GENERATOR", 
    font=("Courier", 13, "bold"), 
    fg=NEON_GREEN, 
    bg=BG_DARK
).pack(pady=(15, 5))

# Mode Selector Frame
frame = tk.LabelFrame(
    root, 
    text=" Select type of password ", 
    fg=NEON_GREEN, 
    bg=BG_DARK, 
    font=("Courier", 10), 
    padx=10, 
    pady=10
)
frame.pack(pady=10, padx=25, fill="x")

mode_var = tk.StringVar(value="Standard")

tk.Radiobutton(
    frame, text="Standard Crypto String", variable=mode_var, value="Standard",
    fg=TEXT_WHITE, bg=BG_DARK, selectcolor=BG_DARK, activebackground=BG_DARK,
    activeforeground=NEON_GREEN, font=("Courier", 9)
).pack(anchor="w")

tk.Radiobutton(
    frame, text="Human Passphrase", variable=mode_var, value="Passphrase",
    fg=TEXT_WHITE, bg=BG_DARK, selectcolor=BG_DARK, activebackground=BG_DARK,
    activeforeground=NEON_GREEN, font=("Courier", 9)
).pack(anchor="w")

tk.Radiobutton(
    frame, text="Pronounceable Nonsense", variable=mode_var, value="Pronounceable",
    fg=TEXT_WHITE, bg=BG_DARK, selectcolor=BG_DARK, activebackground=BG_DARK,
    activeforeground=NEON_GREEN, font=("Courier", 9)
).pack(anchor="w")

# Length Controls
length_frame = tk.Frame(root, bg=BG_DARK)
length_frame.pack(fill="x", padx=30, pady=5)

tk.Label(
    length_frame, text="Length / Complexity:", font=("Courier", 9),
    fg=TEXT_WHITE, bg=BG_DARK
).pack(side="left")

length_scale = tk.Scale(
    length_frame, from_=8, to=24, orient="horizontal", bg=BG_DARK, 
    fg=NEON_GREEN, highlightthickness=0, troughcolor=PANEL_BG, 
    activebackground=NEON_GREEN
)
length_scale.set(12)
length_scale.pack(side="right", fill="x", expand=True, padx=(10, 0))

# Output Entry Field
output_entry = tk.Entry(
    root, width=28, font=("Courier", 11, "bold"), justify="center",
    bg=PANEL_BG, fg=NEON_GREEN, insertbackground=NEON_GREEN, relief="flat"
)
output_entry.pack(pady=15)

# Status Label
status_label = tk.Label(root, text="", font=("Courier", 8, "bold"), bg=BG_DARK)
status_label.pack()

# Action Buttons
btn_frame = tk.Frame(root, bg=BG_DARK)
btn_frame.pack(pady=10)

tk.Button(
    btn_frame, text="GENERATE", command=create_password, font=("Courier", 10, "bold"),
    bg=NEON_GREEN, fg=BG_DARK, activebackground=BG_DARK, activeforeground=NEON_GREEN,
    relief="flat", width=12, cursor="hand2"
).grid(row=0, column=0, padx=10)

tk.Button(
    btn_frame, text="COPY", command=copy_text, font=("Courier", 10, "bold"),
    bg="#333333", fg=TEXT_WHITE, activebackground=NEON_GREEN, activeforeground=BG_DARK,
    relief="flat", width=12, cursor="hand2"
).grid(row=0, column=1, padx=10)

root.mainloop()
