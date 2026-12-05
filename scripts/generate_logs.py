import random

random.seed(1)

events = [
    "NORMAL user=101 ip=10.0.0.11 path=/users/101 status=200",
    "NORMAL user=102 ip=10.0.0.12 path=/users/102 status=200",
    "AUTH_FAILURE user=admin ip=203.0.113.5 path=/login status=401",
    "IDOR_PROBE user=105 ip=198.51.100.7 path=/users/110 status=403",
]

for i in range(100):
    event = random.choices(events, weights=[40, 40, 12, 8])[0]
    print(f"2026-01-01 10:{i // 60:02d}:{i % 60:02d}", event)
