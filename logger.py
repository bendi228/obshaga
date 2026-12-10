import csv
import hashlib
from datetime import datetime



def logger(case_id, activity, category, action):
    with open("log.csv", mode="r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter=";")
        next(reader)
        old_hash = '0' * 64
        for line in reader:
            old_hash = line[7]
    with open('log.csv', 'a', encoding="utf-8", newline='') as file:
        writer = csv.writer(file, delimiter=";")
        now = datetime.now().isoformat()
        date = now[:10]
        time = now[11:19]
        to_hash = str(date)+str(time)+str(case_id)+str(activity)+str(category)+str(action)+str(old_hash)
        new_hash = hashlib.sha256(to_hash.encode()).hexdigest()
        dat = [date, time, case_id, activity, category, action, old_hash, new_hash]
        writer.writerow(dat)
