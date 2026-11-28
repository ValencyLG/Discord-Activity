from pypresence import Presence
import time

# DISCORD BOT ID
CLIENT_ID = "" 

RPC = Presence(CLIENT_ID)
RPC.connect()

print("Discord Rich Presence successfully connected")

RPC.update(
    state="",
    details="",
    start=time.time(),
    large_image=""
    large_text=""   
)

try:
    while True:
        time.sleep(15)
except KeyboardInterrupt:
    print("Rich Presence kapatıldı.")
