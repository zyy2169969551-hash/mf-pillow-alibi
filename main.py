import os

LINE = "I didn't make you late; you set three alarms, snoozed all three, and used me as the getaway car for your dreams."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
