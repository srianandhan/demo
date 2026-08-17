import subprocess
profiles = subprocess.check_output('netsh wlan show profiles',shell=True).decode()
names = [line.split(":")[1].strip()for line in profiles.split("\n")if "all user profile"in line]

if not names:
    print("No WiFi profiles found. Check if you're running as administrator.")
    exit()

for i, name in enumerate(names, 1):
    print(f"[{i}]{name}")
    
ch = int(input("\nchoose wifi number: "))
if ch < 1 or ch > len(names):
    print("Invalid choice!")
    exit()
    
wifi = names[ch - 1]
result = subprocess.check_output(
    f"netsh wlan show profile \"{wifi}\" key=clear",
    shell=True).decode()
print(f"\npassword: {result.split(' :')[1].strip()}")
