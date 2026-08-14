import secrets
import tkinter as tk

import pyperclip


def generate_jwt_secret(length: int = 64) -> str:
    return secrets.token_urlsafe(length)


def copy_to_clipboard(text: str) -> bool:
    try:
        pyperclip.copy(text)
        return True
    except Exception:
        return False


def center_window(root, width: int, height: int) -> None:
    root.update_idletasks()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    root.geometry(f"{width}x{height}+{x}+{y}")


def main() -> None:
    root = tk.Tk()
    root.title("JWT Secret Generator")
    root.resizable(False, False)
    center_window(root, 420, 160)

    root.configure(bg="#f5f5f5")

    title_label = tk.Label(
        root,
        text="JWT Secret Generator",
        font=("Segoe UI", 14, "bold"),
        bg="#f5f5f5",
        fg="#1a1a2e",
    )
    title_label.pack(pady=(20, 4))

    status_label = tk.Label(
        root,
        text="Generating...",
        font=("Segoe UI", 10),
        bg="#f5f5f5",
        fg="#555555",
        wraplength=380,
        justify="center",
    )
    status_label.pack(pady=(4, 4))

# Fallback text box shown only if clipboard copy fails
    fallback_frame = tk.Frame(root, bg="#f5f5f5")
    fallback_text = tk.Entry(
        fallback_frame,
        font=("Consolas", 8),
        state="readonly",
        readonlybackground="#eeeeee",
        fg="#333333",
        relief="flat",
        width=52,
    )
    fallback_text.pack(padx=8)

    close_button = tk.Button(
        root,
        text="Close",
        command=root.destroy,
        font=("Segoe UI", 10),
        bg="#1a1a2e",
        fg="#ffffff",
        activebackground="#2d2d5e",
        activeforeground="#ffffff",
        relief="flat",
        padx=20,
        pady=6,
        cursor="hand2",
    )
    close_button.pack(pady=(4, 16))

    def run_generation():
        secret = generate_jwt_secret()
        if copy_to_clipboard(secret):
            status_label.config(
                text="JWT secret generated and copied to clipboard.",
                fg="#2e7d32",
            )
        else:
            status_label.config(
                text="JWT secret generated, but could not be copied to clipboard.",
                fg="#c62828",
            )
            fallback_text.config(state="normal")
            fallback_text.delete(0, tk.END)
            fallback_text.insert(0, secret)
            fallback_text.config(state="readonly")
            fallback_frame.pack(pady=(0, 8))

    root.after(50, run_generation)
    root.mainloop()


if __name__ == "__main__":
    main()
