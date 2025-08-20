import csv
import random

# Možnosti pro generování dat
cuisines = ["Czech cuisine", "Asian cuisine", "Italian cuisine"]
ad_types = ["citylight", "hostess on the street", "print-on-bus", "promo stand small", "promo stand big", "radio spot", "billboard"]
locations = ["Outskirts", "Park", "Office district", "Housing district", "Industrial district", "Historical center"]

# Funkce pro generování náhodného řádku
def generate_row(id):
    age = random.randint(18, 90)
    gender = random.choice(["Male", "Female"])
    income = random.randint(20, 140)
    ratio = round(random.uniform(0.01, 1), 2)
    cuisine = random.choice(cuisines)
    ad_type = random.choice(ad_types)
    location_sequence = [random.choice(locations) for _ in range(21)]  # 21 náhodných lokací
    return [id, ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=2)), age, gender, income, ratio, cuisine, ad_type] + location_sequence

# Generování X řádků
rows = [generate_row(i + 1) for i in range(3000)]

# Uložení do CSV
with open("DEMOGRAPHY_100g.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

print("CSV soubor byl úspěšně vygenerován.")