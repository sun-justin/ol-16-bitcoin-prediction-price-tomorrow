import os

ENTRY = "$47,150 at the Dec 6 close. The $3.7B liquidation flush ran $52,800 down to $41,541 with Fear & Greed at 9; the bounce already back to ~$45,000 carries to the 50% retracement at $47,150 as shorts cover into the weekend. A daily close under $44,000 voids it and reopens $41,500."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
