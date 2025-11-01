from datetime import datetime

dates = []

with open("notegmyi.txt", "r") as f:
    for line in f:
        if line.startswith("tarix:"):
            tarix_str = line.strip().split(":")[1]
            tarix = datetime.strptime(tarix_str, "%Y-%m-%d")
            dates.append(tarix)

if dates:
    last_date = max(dates)
    last_date = last_date.strftime("%Y-%m-%d")
else:
    pass
