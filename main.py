from fastapi import FastAPI
from datetime import date, timedelta
import random

app = FastAPI()

cities = [
    ("London", "UK"),
    ("Paris", "FR"),
    ("Berlin", "DE"),
    ("Madrid", "ES"),
    ("Rome", "IT"),
]


@app.get("/data")
def get_data():
    start_date = date(2024, 1, 1)
    records = []

    for i in range(30):
        for city, country in cities:
            records.append(
                {
                    "date": str(start_date + timedelta(days=i)),
                    "city": city,
                    "country": country,
                    "temp": random.randint(0, 20),
                    "humidity": random.randint(50, 90),
                    "wind_kph": random.randint(5, 20),
                }
            )

    return {"records": records}
