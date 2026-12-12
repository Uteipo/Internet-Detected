# Internet-Detected
Internet Detected — find out who is using your Wi-Fi! This Python-based utility scans your local network, identifies connected devices, and resolves their hostnames. Built with customtkinter for a sleek dark-mode UI, it uses ThreadPoolExecutor for blazing-fast scanning without freezing the interface.
# Internet Detected 



##  Features
*   **Fast Ping Sweep:** Scans the entire /24 subnet using 50 threads.
*   **ARP Parsing:** Reads the system ARP table with correct encoding (cp866).
*   **Hostname Resolution:** Tries to get the device name for each IP.
*   **Responsive GUI:** Runs in a background thread, so the window never freezes.

##  Tech Stack
*   Python 3
*   `customtkinter` (GUI)
*   `subprocess` (Ping & ARP)
*   `socket` (Network)
*   `threading` & `concurrent.futures` (Multithreading)

##  Usage
1. Download the `Internet Detected.exe` from the **Releases** tab.
2. Run it (requires administrator rights for the best results).
3. Click **"Сканировать сеть"** (Scan Network).

##  Screenshots
<img width="1001" height="678" alt="image" src="https://github.com/user-attachments/assets/8dede13e-3af2-4ae8-8db3-b5e12c2b67c3" />

##  Disclaimer
Use this tool only on networks you own or have permission to scan.
