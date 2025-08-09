# test.py
import requests
import socket
import platform
import time

ANDROID_SERVER = "http://192.168.1.42:5000/log"  # เปลี่ยนให้ตรงกับ Android IP

def get_data():
    return {
        "device": socket.gethostname(),
        "ip": socket.gethostbyname(socket.gethostname()),
        "os": platform.system(),
        "os_version": platform.version(),
        "time": time.ctime()
    }

def send_data():
    try:
        data = get_data()
        r = requests.post(ANDROID_SERVER, json=data)
        print("✅ Sent:", r.status_code)
    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    send_data()
