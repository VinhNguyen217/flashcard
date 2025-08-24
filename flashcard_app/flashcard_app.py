import tkinter as tk
from tkinter import messagebox
import pandas as pd
import random

# ===================== DATA ===================== #
try:
    data = pd.read_csv("words.csv")
except FileNotFoundError:
    messagebox.showerror("Lỗi", "Không tìm thấy file words.csv")
    exit()

original_list = data.to_dict(orient="records")
to_learn = []
current_card = {}
word_limit = 0
waiting_for_next = False

# ================== FUNCTIONS ================== #
def ask_word_limit():
    popup = tk.Toplevel(window)
    popup.title("Chọn số lượng từ muốn học")
    popup.config(padx=20, pady=20, bg="#FAF9F6")

    label = tk.Label(popup, text="Bạn muốn học bao nhiêu từ hôm nay?", font=("Calibri", 12), bg="#FAF9F6")
    label.pack(pady=10)

    entry = tk.Entry(popup, font=("Calibri", 14), width=10, justify="center")
    entry.pack(pady=5)
    entry.focus()

    def confirm():
        global word_limit, to_learn
        try:
            limit = int(entry.get())
            if limit < 1:
                raise ValueError

            word_limit = min(limit, len(original_list))
            to_learn = random.sample(original_list, word_limit)
            popup.destroy()
            next_card()
        except ValueError:
            messagebox.showerror("Lỗi", "Vui lòng nhập một số nguyên dương.")

    confirm_btn = tk.Button(popup, text="Bắt đầu học", command=confirm, font=("Calibri", 12))
    confirm_btn.pack(pady=10)

    popup.transient(window)
    popup.grab_set()
    window.wait_window(popup)
def next_card():
    global current_card, to_learn, waiting_for_next

    if not to_learn:
        ask_restart()
        return

    feedback_label.config(text="")
    user_input.delete(0, tk.END)
    current_card = to_learn.pop(0)
    word_label.config(text=current_card["English"])
    waiting_for_next = False


def check_answer():
    global waiting_for_next
    user_answer = user_input.get().strip().lower()
    correct_answer = current_card["Vietnamese"].strip().lower()

    if user_answer == correct_answer:
        feedback_label.config(text="✅ Đúng rồi!", fg="green")
    else:
        feedback_label.config(
            text=f"❌ Sai. Đáp án đúng là: {current_card['Vietnamese']}", fg="red"
        )

    waiting_for_next = True


def handle_enter(event):
    if waiting_for_next:
        next_card()
    else:
        check_answer()


def ask_restart():
    popup = tk.Toplevel(window)
    popup.title("Hoàn tất")
    popup.config(bg="#FAF9F6", padx=20, pady=20)

    label = tk.Label(
        popup,
        text="Bạn đã học hết tất cả các từ!\nBạn có muốn học lại từ đầu không?",
        font=("Calibri", 11),
        bg="#FAF9F6",
        justify="center"
    )
    label.pack(pady=10)
    yes_button = tk.Button(
        popup,
        text="Có",
        font=("Calibri", 11),
        width=10,
        command=lambda: [popup.destroy(), restart_learning()]
    )
    yes_button.pack(side="left", padx=10, pady=10)

    no_button = tk.Button(
        popup,
        text="Không",
        font=("Calibri", 11),
        width=10,
        command=lambda: [popup.destroy(), window.destroy()]
    )
    no_button.pack(side="right", padx=10, pady=10)

    popup.transient(window)
    popup.grab_set()
    window.wait_window(popup)


def restart_learning():
    ask_word_limit()

window = tk.Tk()
window.title("Học Từ Vựng Tiếng Anh")
window.config(padx=30, pady=30, bg="#FAF9F6")

word_label = tk.Label(window, text="", font=("Calibri", 32, "bold"), bg="#FAF9F6", fg="#2C3E50")
word_label.pack(pady=20)

user_input = tk.Entry(window, font=("Verdana", 15), width=30, justify="center")
user_input.pack(pady=10)
user_input.bind("<Return>", handle_enter)

check_button = tk.Button(window, text="Kiểm tra", command=check_answer, font=("Calibri", 14))
check_button.pack(pady=5)

feedback_label = tk.Label(window, text="", font=("Calibri", 14), bg="#FAF9F6")
feedback_label.pack(pady=10)

next_button = tk.Button(window, text="Tiếp theo", command=next_card, font=("Calibri", 14))
next_button.pack(pady=10)

ask_word_limit()
window.mainloop()