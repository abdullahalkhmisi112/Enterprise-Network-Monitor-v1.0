import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from ping_tools import PingTool
from network_tools import NetworkTools
from scanner import PortScanner


# ==========================================
# Window
# ==========================================

root = tk.Tk()

root.title("Enterprise Network Monitor")

root.geometry("1200x700")

root.minsize(1100,650)

root.configure(bg="#1E1E1E")


# ==========================================
# Colors
# ==========================================

BG = "#1E1E1E"
SIDEBAR = "#252526"
BUTTON = "#0E639C"
TEXT = "white"
OUTPUT = "#181818"


# ==========================================
# Title
# ==========================================

title = tk.Label(

    root,

    text="Enterprise Network Monitor",

    bg=BG,

    fg=TEXT,

    font=("Segoe UI",24,"bold")

)

title.pack(
    fill="x",
    pady=10
)


# ==========================================
# Main Frame
# ==========================================

main_frame = tk.Frame(
    root,
    bg=BG
)

main_frame.pack(
    fill="both",
    expand=True
)


# ==========================================
# Sidebar
# ==========================================

sidebar = tk.Frame(

    main_frame,

    bg=SIDEBAR,

    width=220

)

sidebar.pack(

    side="left",

    fill="y"

)

sidebar.pack_propagate(False)


# ==========================================
# Content
# ==========================================

content = tk.Frame(
    main_frame,
    bg=BG
)

content.pack(
    side="right",
    fill="both",
    expand=True
)

# ==========================================
# Output Title
# ==========================================

output_title = tk.Label(
    content,
    text="Results",
    bg=BG,
    fg="white",
    font=("Segoe UI",16,"bold")
)

output_title.pack(
    anchor="w",
    padx=20,
    pady=(15,5)
)


# ==========================================
# Output Box
# ==========================================

output = tk.Text(

    content,

    bg=OUTPUT,

    fg="#00FF7F",

    insertbackground="white",

    font=("Consolas",11),

    relief="flat"

)

output.pack(

    fill="both",

    expand=True,

    padx=20,

    pady=(0,20)

)

# ==========================================
# Status Bar
# ==========================================

status = tk.Label(

    root,

    text="Status : Ready",

    anchor="w",

    bg=SIDEBAR,

    fg="white"

)

status.pack(

    fill="x"

)

# ==========================================
# Functions
# ==========================================

def clear_output():

    output.delete("1.0", tk.END)


def set_status(text):

    status.config(
        text=f"Status : {text}"
    )


def ping_device():

    host = simpledialog.askstring(

        "Ping",

        "Enter IP Address or Hostname"

    )

    if not host:
        return

    clear_output()

    set_status("Running Ping...")

    result = PingTool.ping(host)

    output.insert(

        tk.END,

        result

    )

    set_status("Ready")

    # ==========================================
# DNS Lookup
# ==========================================

def dns_lookup():

    host = simpledialog.askstring(

        "DNS Lookup",

        "Enter Hostname"

    )

    if not host:
        return

    clear_output()

    set_status("Running DNS Lookup...")

    result = NetworkTools.dns_lookup(host)

    output.insert(

        tk.END,

        result

    )

    set_status("Ready")


# ==========================================
# Port Scanner
# ==========================================

def port_scanner():

    host = simpledialog.askstring(

        "Port Scanner",

        "Enter IP Address"

    )

    if not host:
        return

    clear_output()

    set_status("Scanning Ports...")

    result = PortScanner.scan(host)

    output.insert(

        tk.END,

        result

    )

    set_status("Ready")


# ==========================================
# System Information
# ==========================================

def system_info():

    import platform
    import socket

    clear_output()

    set_status("Loading System Information...")

    info = f"""
========================================

Computer Name

{socket.gethostname()}

========================================

Operating System

{platform.system()}

========================================

Release

{platform.release()}

========================================

Machine

{platform.machine()}

========================================

Processor

{platform.processor()}

========================================
"""

    output.insert(

        tk.END,

        info

    )

    set_status("Ready")

    # ==========================================
# Export
# ==========================================

def export_results():

    from tkinter import filedialog

    file = filedialog.asksaveasfilename(

        defaultextension=".txt",

        filetypes=[("Text File","*.txt")]

    )

    if not file:
        return

    with open(

        file,

        "w",

        encoding="utf-8"

    ) as f:

        f.write(

            output.get("1.0",tk.END)

        )

    messagebox.showinfo(

        "Success",

        "Report exported successfully."

    )

    # ==========================================
# Sidebar Buttons
# ==========================================

buttons = [

    ("Dashboard", clear_output),

    ("Ping", ping_device),

    ("DNS Lookup", dns_lookup),

    ("Port Scanner", port_scanner),

    ("System Info", system_info),

    ("Export Report", export_results)

]

for text, command in buttons:

    btn = tk.Button(

        sidebar,

        text=text,

        command=command,

        bg="#0E639C",

        fg="white",

        activebackground="#1177BB",

        activeforeground="white",

        font=("Segoe UI", 11, "bold"),

        relief="flat",

        cursor="hand2",

        padx=10,

        pady=10

    )

    btn.pack(

        fill="x",

        padx=15,

        pady=8

    )


# ==========================================
# Welcome Message
# ==========================================

output.insert(

    tk.END,

    """
=============================================

Enterprise Network Monitor

Version 1.0

=============================================

Welcome.

Select a tool from the left menu.

Available Modules

✔ Ping

✔ DNS Lookup

✔ Port Scanner

✔ System Information

✔ Export Report

=============================================

"""

)


# ==========================================
# Run
# ==========================================

root.mainloop()