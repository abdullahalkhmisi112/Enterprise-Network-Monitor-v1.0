import tkinter as tk


class Dashboard:

    def __init__(self, parent):

        self.parent = parent

        self.frame = tk.Frame(
            parent,
            bg="#1E1E1E"
        )

        self.title = tk.Label(
            self.frame,
            text="Dashboard",
            font=("Segoe UI", 22, "bold"),
            fg="white",
            bg="#1E1E1E"
        )

        self.title.pack(pady=20)

        self.online = tk.Label(
            self.frame,
            text="🟢 Devices Online : 0",
            font=("Segoe UI", 14),
            fg="lime",
            bg="#1E1E1E"
        )

        self.online.pack(pady=8)

        self.offline = tk.Label(
            self.frame,
            text="🔴 Devices Offline : 0",
            font=("Segoe UI", 14),
            fg="red",
            bg="#1E1E1E"
        )

        self.offline.pack(pady=8)

        self.total = tk.Label(
            self.frame,
            text="🌐 Total Scans : 0",
            font=("Segoe UI", 14),
            fg="white",
            bg="#1E1E1E"
        )

        self.total.pack(pady=8)

    def show(self):

        self.frame.pack(
            fill="both",
            expand=True
        )

    def hide(self):

        self.frame.pack_forget()
        