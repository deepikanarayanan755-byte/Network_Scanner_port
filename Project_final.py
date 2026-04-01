import socket
import threading
import tkinter as tk
from tkinter import ttk, messagebox

# Port → (Service, Risk Level)
COMMON_PORTS = {
    21: ('FTP', 'High'),
    22: ('SSH', 'Medium'),
    23: ('Telnet', 'High'),
    25: ('SMTP', 'Low'),
    53: ('DNS', 'Low'),
    80: ('HTTP', 'Medium'),
    110: ('POP3', 'Medium'),
    139: ('NetBIOS', 'High'),
    143: ('IMAP', 'Low'),
    443: ('HTTPS', 'Low'),
    445: ('SMB', 'High'),
    3306: ('MySQL', 'High'),
    3389: ('RDP', 'High')
}

class Scanner:
    def __init__(self, target, start, end):
        self.target = target
        self.start = start
        self.end = end
        self.running = False

    def scan(self, callback):
        self.running = True
        for port in range(self.start, self.end + 1):
            if not self.running:
                break
            try:
                s = socket.socket()
                s.settimeout(0.5)
                if s.connect_ex((self.target, port)) == 0:
                    service, risk = COMMON_PORTS.get(port, ("Unknown", "Unknown"))
                    callback(port, service, risk)
                s.close()
            except:
                pass

    def stop(self):
        self.running = False


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Advanced Port Scanner + Risk Analyzer")
        self.geometry("750x450")
        self.configure(bg="#1e1e1e")

        self.scanner = None
        self.create_ui()

    def create_ui(self):
        top = tk.Frame(self, bg="#1e1e1e")
        top.pack(pady=10)

        tk.Label(top, text="Target:", fg="white", bg="#1e1e1e").grid(row=0, column=0)
        self.target_entry = tk.Entry(top, width=20)
        self.target_entry.grid(row=0, column=1, padx=5)

        tk.Label(top, text="Start:", fg="white", bg="#1e1e1e").grid(row=0, column=2)
        self.start_entry = tk.Entry(top, width=8)
        self.start_entry.insert(0, "1")
        self.start_entry.grid(row=0, column=3)

        tk.Label(top, text="End:", fg="white", bg="#1e1e1e").grid(row=0, column=4)
        self.end_entry = tk.Entry(top, width=8)
        self.end_entry.insert(0, "1024")
        self.end_entry.grid(row=0, column=5)

        tk.Button(top, text="Start", command=self.start_scan, bg="green", fg="white").grid(row=1, column=2, pady=10)
        tk.Button(top, text="Stop", command=self.stop_scan, bg="red", fg="white").grid(row=1, column=3)

        # Table with Risk column
        self.tree = ttk.Treeview(self, columns=("Port", "Service", "Risk"), show="headings")
        self.tree.heading("Port", text="Port")
        self.tree.heading("Service", text="Service")
        self.tree.heading("Risk", text="Risk Level")

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        # Color tags
        self.tree.tag_configure("High", foreground="red")
        self.tree.tag_configure("Medium", foreground="orange")
        self.tree.tag_configure("Low", foreground="green")

    def start_scan(self):
        target = self.target_entry.get()
        try:
            start = int(self.start_entry.get())
            end = int(self.end_entry.get())
        except:
            messagebox.showerror("Error", "Invalid ports")
            return

        try:
            ip = socket.gethostbyname(target)
        except:
            messagebox.showerror("Error", "Invalid host")
            return

        self.tree.delete(*self.tree.get_children())

        self.scanner = Scanner(ip, start, end)

        thread = threading.Thread(
            target=self.scanner.scan,
            args=(self.add_result,),
            daemon=True
        )
        thread.start()

    def stop_scan(self):
        if self.scanner:
            self.scanner.stop()

    # FIX: thread-safe UI update
    def add_result(self, port, service, risk):
        self.after(0, lambda: self.insert_row(port, service, risk))

    def insert_row(self, port, service, risk):
        self.tree.insert("", "end", values=(port, service, risk), tags=(risk,))


if __name__ == "__main__":
    app = App()
    app.mainloop()