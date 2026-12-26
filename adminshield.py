import socket
from datetime import datetime

PORTS = {
    21: ("FTP", "خطر: نقل ملفات بلا تشفير"),
    22: ("SSH", "تحقق: الدخول عن بعد لازم يكون محمي"),
    23: ("Telnet", "خطر كبير: بلا تشفير"),
    80: ("HTTP", "تحقق: موقع بلا HTTPS"),
    443: ("HTTPS", "مليح: مشفر"),
    445: ("SMB", "خطر: مشاركة ملفات ويندوز"),
    3389: ("RDP", "خطر: سطح المكتب عن بعد"),
}

print("AdminShield DZ - فحص أمني للإدارات")
print("استعملو غير على شبكة عندك إذن مكتوب تفحصها")
target = input("دخل IP تاع جهاز واحد للتجربة: ").strip()

print("\nالتاريخ:", datetime.now())
print("الجهاز:", target)
found = []

for port, (name, note) in PORTS.items():
    s = socket.socket()
    s.settimeout(0.6)
    if s.connect_ex((target, port)) == 0:
        print(f"[مفتوح] {port} {name} - {note}")
        found.append(port)
    s.close()

if not found:
    print("ما لقينا حتى منفذ من القائمة مفتوح")
print("\nكمل الفحص")
