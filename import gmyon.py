import tarixler
from datetime import datetime
from gmyon import elave



now_date = datetime.now()
now_date = now_date.strftime("%Y-%m-%d")
last_date = tarixler.last_date

if now_date > last_date:
    with open("notegmyi.txt", "a") as f:
        f.write(f"\ntarix:{now_date}\n")

elave()