import customtkinter as ctk
from generator.engine import generate_password, calculate_strength
import tkinter as tk

class PasswordGeneratorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Secure Shield - Password Generator")
        self.geometry("540x680")
        self.resizable(False, False)
        
        # Appearance configuration
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        # State variables
        self.length_var = tk.IntVar(value=16)
        self.upper_var = tk.BooleanVar(value=True)
        self.lower_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        self.exclude_similar_var = tk.BooleanVar(value=False)
        self.history = []

        self._build_ui()
        self._on_generate()

    def _build_ui(self):
        # Header Frame
        header_frame = ctk.CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=30, pady=(25, 10))
        
        title_label = ctk.CTkLabel(header_frame, text="🛡️ SECURE SHIELD", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.pack(anchor="w")
        
        subtitle_label = ctk.CTkLabel(header_frame, text="Robust Crypotographic Password Utility", text_color="#95A5A6", font=ctk.CTkFont(size=13))
        subtitle_label.pack(anchor="w")

        # Result Box Frame
        res_frame = ctk.CTkFrame(self)
        res_frame.pack(fill="x", padx=30, pady=15)

        self.password_entry = ctk.CTkEntry(res_frame, font=ctk.CTkFont(size=18, family="Courier"), justify="center", height=50)
        self.password_entry.pack(side="left", fill="x", expand=True, padx=(15, 10), pady=15)
        
        self.copy_btn = ctk.CTkButton(res_frame, text="Copy", width=80, height=50, command=self._on_copy, font=ctk.CTkFont(weight="bold"))
        self.copy_btn.pack(side="right", padx=(0, 15), pady=15)

        # Strength Indicator Frame
        strength_frame = ctk.CTkFrame(self, fg_color="transparent")
        strength_frame.pack(fill="x", padx=30, pady=(0, 10))

        self.strength_label = ctk.CTkLabel(strength_frame, text="Strength: Unknown", font=ctk.CTkFont(weight="bold"))
        self.strength_label.pack(side="left")

        self.strength_bar = ctk.CTkProgressBar(strength_frame, height=8, width=250)
        self.strength_bar.pack(side="right", pady=10)
        self.strength_bar.set(0.0)

        # Parameters Box Frame
        config_frame = ctk.CTkFrame(self)
        config_frame.pack(fill="both", expand=True, padx=30, pady=10)

        config_title = ctk.CTkLabel(config_frame, text="SPECIFICATION CONTROLS", font=ctk.CTkFont(size=12, weight="bold"), text_color="#7F8C8D")
        config_title.pack(anchor="w", padx=20, pady=(15, 10))

        # Slider Frame
        slider_row = ctk.CTkFrame(config_frame, fg_color="transparent")
        slider_row.pack(fill="x", padx=20, pady=5)

        self.slider_label = ctk.CTkLabel(slider_row, text="Length: 16", font=ctk.CTkFont(size=14, weight="bold"))
        self.slider_label.pack(side="left")

        slider = ctk.CTkSlider(slider_row, from_=8, to=64, variable=self.length_var, command=self._on_slider_update)
        slider.pack(side="right", fill="x", expand=True, padx=(20, 0))

        # Options Frame
        opts_frame = ctk.CTkFrame(config_frame, fg_color="transparent")
        opts_frame.pack(fill="x", padx=20, pady=10)

        self.chk_upper = ctk.CTkCheckBox(opts_frame, text="A-Z (Uppercase)", variable=self.upper_var, command=self._on_generate)
        self.chk_upper.grid(row=0, column=0, sticky="w", pady=8, padx=(0, 20))

        self.chk_lower = ctk.CTkCheckBox(opts_frame, text="a-z (Lowercase)", variable=self.lower_var, command=self._on_generate)
        self.chk_lower.grid(row=0, column=1, sticky="w", pady=8)

        self.chk_digits = ctk.CTkCheckBox(opts_frame, text="0-9 (Digits)", variable=self.digits_var, command=self._on_generate)
        self.chk_digits.grid(row=1, column=0, sticky="w", pady=8, padx=(0, 20))

        self.chk_symbols = ctk.CTkCheckBox(opts_frame, text="Special Symbols", variable=self.symbols_var, command=self._on_generate)
        self.chk_symbols.grid(row=1, column=1, sticky="w", pady=8)

        self.chk_exclude = ctk.CTkCheckBox(opts_frame, text="Exclude Similar (e.g. l, 1, o, O)", variable=self.exclude_similar_var, command=self._on_generate)
        self.chk_exclude.grid(row=2, column=0, columnspan=2, sticky="w", pady=12)

        # Generate Trigger Action
        self.gen_btn = ctk.CTkButton(self, text="Generate Password", height=50, fg_color="#1F6AA5", hover_color="#144870", font=ctk.CTkFont(size=16, weight="bold"), command=self._on_generate)
        self.gen_btn.pack(fill="x", padx=30, pady=15)

        # Session History Display Panel
        hist_frame = ctk.CTkFrame(self, height=100)
        hist_frame.pack(fill="both", padx=30, pady=(0, 25))

        hist_title = ctk.CTkLabel(hist_frame, text="SESSION HISTORY (RECENT 3)", font=ctk.CTkFont(size=10, weight="bold"), text_color="#7F8C8D")
        hist_title.pack(anchor="w", padx=20, pady=(10, 5))

        self.hist_box = ctk.CTkTextbox(hist_frame, height=60, font=ctk.CTkFont(size=11, family="Courier"), fg_color="transparent")
        self.hist_box.pack(fill="both", expand=True, padx=15, pady=(0, 5))
        self.hist_box.configure(state="disabled")

    def _on_slider_update(self, value):
        self.slider_label.configure(text=f"Length: {int(value)}")
        self._on_generate()

    def _on_generate(self):
        password = generate_password(
            length=int(self.length_var.get()),
            use_upper=self.upper_var.get(),
            use_lower=self.lower_var.get(),
            use_digits=self.digits_var.get(),
            use_symbols=self.symbols_var.get(),
            exclude_similar=self.exclude_similar_var.get()
        )

        self.password_entry.configure(state="normal")
        self.password_entry.delete(0, tk.END)
        
        if not password:
            self.password_entry.insert(0, "[Select at least one setting]")
            self.password_entry.configure(state="disabled")
            self.strength_bar.set(0.0)
            self.strength_label.configure(text="Strength: Low Config", text_color="#E74C3C")
            return

        self.password_entry.insert(0, password)
        self.password_entry.configure(state="disabled")

        # Update dynamic strength metrics UI
        fraction, label, color = calculate_strength(password)
        self.strength_bar.set(fraction)
        self.strength_bar.configure(progress_color=color)
        self.strength_label.configure(text=f"Strength: {label}", text_color=color)

        # Save into history if it is a new gen
        if not self.history or self.history[-1] != password:
            self.history.append(password)
            if len(self.history) > 3:
                self.history.pop(0)
            self._update_history_widget()

    def _update_history_widget(self):
        self.hist_box.configure(state="normal")
        self.hist_box.delete("1.0", tk.END)
        hist_text = "\n".join(self.history[::-1])
        self.hist_box.insert("1.0", hist_text)
        self.hist_box.configure(state="disabled")

    def _on_copy(self):
        password = self.password_entry.get()
        if password and password != "[Select at least one setting]":
            try:
                self.clipboard_clear()
                self.clipboard_append(password)
                self.update()
                self.copy_btn.configure(text="Copied!", fg_color="#2ECC71")
            except Exception:
                self.copy_btn.configure(text="Error", fg_color="#E74C3C")
            
            self.after(1500, lambda: self.copy_btn.configure(text="Copy", fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"]))

if __name__ == "__main__":
    app = PasswordGeneratorApp()
    app.mainloop()
