🔐 Network Port Scanner with Risk Analysis

📌 Overview

The Network Port Scanner with Risk Analysis is a GUI-based cybersecurity tool developed using Python. It scans a target system (IP address or hostname) to identify open ports, detect running services, and evaluate the security risk level associated with each port.

This project is designed for educational purposes and helps users understand basic networking, port scanning techniques, and security analysis.

---

🚀 Features

🔍 Scanning Capabilities

- Scan open ports on a target system
- Supports TCP port scanning
- Fast performance using multi-threading

🎯 Scan Modes

- ⚡ Quick Scan – Scans common ports (fast)
- 🔍 Full Scan – Scans all ports (1–65535)
- 🎯 Custom Scan – User-defined port range

📊 Output & Interface

- GUI-based interface (Tkinter)
- Table format output (Port | Service | Risk Level)
- Real-time progress bar
- Live scanning status updates

🚨 Risk Analysis

Each open port is classified into:

- 🔴 HIGH Risk → Remote access / database ports (SSH, RDP, MySQL)
- 🟠 MEDIUM Risk → Web services (HTTP, HTTPS)
- 🟢 LOW Risk → Other ports

🛠 Additional Features

- Stop scan functionality
- Save results to file
- Target hostname resolution
- Error handling

---

🛠️ Technologies Used

- Python 3
- Tkinter (GUI Development)
- Socket Programming
- Threading
- Queue (Thread communication)

---

📂 Project Structure

project-folder/
│
├── port_scanner.py
├── README.md

---

⚙️ Installation Guide

1️⃣ Install Python

Download from official website and install Python.

👉 Make sure to enable: Add Python to PATH

---

2️⃣ Verify Python Installation

python --version

---

3️⃣ Check Tkinter

python -m tkinter

✔ If a window opens → Tkinter is working
❌ If error → install:

pip install tk

---

▶️ How to Run

1. Open Command Prompt / Terminal
2. Navigate to project folder
3. Run the program:

python port_scanner.py

---

🧪 How to Use

1. Enter Target IP / Hostname
2. Select Scan Mode
3. Enter port range (for custom mode)
4. Click Start Scan
5. View results in table
6. Save results if needed

---

📊 Sample Output

Port| Service| Risk
22| SSH| HIGH 🔴
80| HTTP| MEDIUM 🟠
443| HTTPS| MEDIUM 🟠


---

⚠️ Disclaimer

This tool is intended for:

- Educational purposes
- Learning networking concepts

❌ Do NOT use this tool on unauthorized systems
✔ Only scan systems you own or have permission to test

---

📚 Learning Outcomes

- Understanding TCP/IP and port scanning
- Basics of cybersecurity and vulnerability detection
- GUI development using Tkinter
- Multithreading in Python

---

🔮 Future Enhancements

- 🎨 Modern UI design (dark theme)
- 📊 Risk score (0–100)
- 🌐 OS detection
- 🧠 Vulnerability suggestions
- 📁 Export results (CSV / PDF)
- 🔔 Notification system

---

🧠 Working Principle

1. User enters target (IP/hostname)
2. System resolves hostname → IP address
3. Scanner attempts TCP connection on each port
4. If connection successful → port is open
5. Service and risk level are identified
6. Results displayed in GUI

---
