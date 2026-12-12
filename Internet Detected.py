
import socket
import subprocess
import re
import customtkinter as ctk
import threading
from concurrent.futures import ThreadPoolExecutor
socket.setdefaulttimeout(1.0)
ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')
def finish_scan():
    progress_bar.stop()
    scan_button.configure(state='normal')
def get_locate_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(('8.8.8.8', 80))
        return sock.getsockname()[0]
    except OSError:
        return 'Нет сети'
    finally:
        sock.close()
def ping(ip):
    subprocess.run(
        f'ping -n 1 -w 300 {ip}',
        shell=True,
        stdout=subprocess.DEVNULL, 
        stderr=subprocess.DEVNULL,
        creationflags=subprocess.CREATE_NO_WINDOW
    )
def ping_sweep(local_ip):
    app.after(0, update_gui, "Пингую сеть... Пожалуйста, подождите.")
    prefix = local_ip.rsplit('.', 1)[0]
    ips = [f'{prefix}.{i}' for i in range(1, 255)]
    with ThreadPoolExecutor(max_workers=50) as executor:
        list(executor.map(ping, ips))
def get_device_name(ip):
    try:
        name, _, _ = socket.gethostbyaddr(ip)
        return name
    except (socket.herror, socket.timeout, OSError):
        return "Unknown"
def scan_worker():
    try:
        ip = get_locate_ip()
        if ip == 'Нет сети':
            app.after(0, update_gui, "Нет подключения к сети")
            return
        ping_sweep(ip)
        devices = get_arp_table()
        if not devices:
            app.after(0, update_gui, "Устройства не найдены. Проверьте сеть.")
            return
        devices.sort(key=lambda d: tuple(map(int, d["ip"].split("."))))
        with ThreadPoolExecutor(max_workers=20) as executor:
            names = list(executor.map(get_device_name, [d["ip"] for d in devices]))
        output_text = f"Мой локальный IP: {ip}\n\n"
        for device, name in zip(devices, names):
            output_text += f'IP: {device["ip"]} | MAC: {device["mac"]} | Name: {name}\n'
        app.after(0, update_gui, output_text)
    except Exception as e:
        app.after(0, update_gui, f"Ошибка при сканировании:\n{e}")
def update_gui(text):
    result_box.configure(state='normal')
    result_box.delete('1.0', 'end')
    result_box.insert('end', text)
    result_box.configure(state='disabled')
def start_scan():
    scan_button.configure(state='disabled')
    progress_bar.start()
    thread = threading.Thread(target=scan_worker, daemon=True)
    thread.start()
app = ctk.CTk()
app.title('Internet Detected')
app.geometry('1000x650')
title = ctk.CTkLabel(app, text='Internet Detected', font=ctk.CTkFont(family='Segoe UI', size=22, weight='bold'))
title.pack(pady=(22, 4))
subtitle = ctk.CTkLabel(app, text='Просмотр кто подключен к вашему Internet', font=ctk.CTkFont(family='Segoe UI', size=13), text_color='#a1a1aa')
subtitle.pack(pady=(0, 20))
scan_button = ctk.CTkButton(app, text="Сканировать сеть", command=start_scan)
progress_bar = ctk.CTkProgressBar(app, mode="indeterminate")
progress_bar.pack(pady=(0, 12))
scan_button.pack(pady=(0, 12))
result_box = ctk.CTkTextbox(app, width=1000, height=500)
result_box.pack(pady=(0, 20))
def get_arp_table():
    result = subprocess.run(
        'arp -a',
        shell=True,
        capture_output=True,
        text=True,
        encoding='cp866',
        errors='ignore',
        creationflags=subprocess.CREATE_NO_WINDOW
    )
    pattern = r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})\s+([0-9a-fA-F]{2}(?:[-:][0-9a-fA-F]{2}){5})'
    matches = re.findall(pattern, result.stdout)
    arp_list = []
    for ip, mac in matches:
        if ip.startswith(('224', '239')) or ip.endswith('.255') or mac.lower() == 'ff-ff-ff-ff-ff-ff':
            continue
        arp_list.append({"ip": ip, "mac": mac})
    return arp_list
if __name__ == '__main__':

    app.mainloop()
