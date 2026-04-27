import tkinter as tk
from tkinter import ttk

class SMS:
    def __init__(self, sender, message):
        self.sender = sender
        self.message = message
        self.score = self.calculate_score() 
        self.priority = self.get_priority()

    def calculate_score(self):
        msg = self.message.lower()
        sender = self.sender.lower()
        score = 0

        keywords = {
            "otp": 5, "exam": 4, "deadline": 5, "urgent": 5,
            "interview": 4, "payment": 4, "bill": 4,
            "sale": -3, "offer": -2, "discount": -3
        }

        important = {"bank": 5, "college": 4, "placement": 4, "eb": 4}

        for word, val in keywords.items():
            if word in msg:
                score += val

        if sender in important:
            score += important[sender]

        return score

    def get_priority(self):
        if self.score >= 5:
            return "High"
        elif self.score >= 2:
            return "Medium"
        else:
            return "Low"


# ------------------ MAIN UI ------------------
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart SMS Priority System")
        self.root.geometry("900x550")
        self.root.configure(bg="#f0f2f5")

        self.sms_list = []

        # Title
        title = tk.Label(root, text="SMART SMS PRIORITY SYSTEM",
                         font=("Arial", 20, "bold"),
                         bg="#2c6aa0", fg="white", pady=10)
        title.pack(fill="x")

        # Input Section
        frame = tk.Frame(root, bg="#f0f2f5")
        frame.pack(pady=15)

        tk.Label(frame, text="Sender:", font=("Arial", 12), bg="#f0f2f5").grid(row=0, column=0, padx=10)
        self.sender = tk.Entry(frame, width=25)
        self.sender.grid(row=0, column=1)

        tk.Label(frame, text="Message:", font=("Arial", 12), bg="#f0f2f5").grid(row=0, column=2, padx=10)
        self.message = tk.Entry(frame, width=40)
        self.message.grid(row=0, column=3)

        # Buttons
        btn_frame = tk.Frame(root, bg="#f0f2f5")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Add SMS", bg="#2d7dd2", fg="white",
                  width=15, command=self.add_sms).grid(row=0, column=0, padx=10)

        tk.Button(btn_frame, text="Sort by Priority", bg="#2ca02c", fg="white",
                  width=15, command=self.sort_sms).grid(row=0, column=1, padx=10)

        tk.Button(btn_frame, text="Clear", bg="#ff7f0e", fg="white",
                  width=15, command=self.clear).grid(row=0, column=2, padx=10) 

        # Table (Score removed)
        columns = ("Sender", "Message", "Priority")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=15)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center")

        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

        # Style
        style = ttk.Style()
        style.theme_use("default")

        style.configure("Treeview", font=("Arial", 11), rowheight=30)
        style.configure("Treeview.Heading", font=("Arial", 12, "bold"))

    # ---------------- FUNCTIONS ----------------
    def add_sms(self):
        sender = self.sender.get()
        message = self.message.get()

        if sender == "" or message == "":
            return

        sms = SMS(sender, message)
        self.sms_list.append(sms)

        self.tree.insert("", "end",
                         values=(sms.sender, sms.message, sms.priority),
                         tags=(sms.priority,))

        self.apply_colors()

        self.sender.delete(0, tk.END)
        self.message.delete(0, tk.END)

    def apply_colors(self):
        self.tree.tag_configure("High", background="#ffcccc")
        self.tree.tag_configure("Medium", background="#fff2cc")
        self.tree.tag_configure("Low", background="#ccffcc")

    def sort_sms(self):
        order = {"High": 1, "Medium": 2, "Low": 3}
        self.sms_list.sort(key=lambda x: order[x.priority])

        for i in self.tree.get_children():
            self.tree.delete(i)

        for sms in self.sms_list:
            self.tree.insert("", "end",
                             values=(sms.sender, sms.message, sms.priority),
                             tags=(sms.priority,))

        self.apply_colors()

    def clear(self):
        self.sms_list.clear()
        for i in self.tree.get_children():
            self.tree.delete(i)


# ---------------- RUN ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()