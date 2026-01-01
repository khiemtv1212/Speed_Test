import subprocess
import re

host = "8.8.8.8"
count = "5"

result = subprocess.run(
    ["ping", "-n", count, host],
    capture_output=True,
    text=True
)

print(result.stdout)

# Lấy % packet loss
loss = re.search(r"(\d+)% loss", result.stdout)
if loss:
    print("Packet loss:", loss.group(1), "%")

