import re
print("🏴‍☠️ فاحص كلمات السر - قرصان تعز 🏴‍☠️")
pwd = input("اكتب كلمة سر تفحصها: ")

points = 0
if len(pwd) >= 12: points += 1
if re.search(r"[A-Z]", pwd): points += 1
if re.search(r"[a-z]", pwd): points += 1  
if re.search(r"[0-9]", pwd): points += 1
if re.search(r"[!@#$%^&*]", pwd): points += 1

print(f"\nالنتيجة: {points}/5")
if points == 5: print("✅ وحش! مستحيل تنكسر")
elif points >= 3: print("⚠️ متوسطة - طورها")
else: print("❌ ضعيفة - غيرها فوراً")

print("\nعهد قرصان تعز: والله لن ااذي اي شخص")
