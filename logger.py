import csv
import hashlib
from datetime import datetime
now = datetime.now().isoformat()
data = {}
with open("log.csv", mode="r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")
    next(reader)
    for line in reader:
        date = line[0]
        time = line[1]
        case_id = int(line[2])
        activity = line[3]
        category = line[4]
        action = line[5]
        old_hash = line[6]
        now_hash = line[7]
        data[case_id] = [date, time, activity, category, action, old_hash, now_hash]
print(data)