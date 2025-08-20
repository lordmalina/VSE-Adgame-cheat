import csv
from collections import Counter

class Person:
    def __init__(self, id, name, age, gender, weekly_income, preffered_quality, favourite_category, favourite_ad_type, place_and_time):
        self.id = id
        self.name = name
        self.age = int(age)
        self.gender = gender
        self.weekly_income = int(weekly_income)
        self.preffered_quality = float(preffered_quality)
        self.favourite_category = favourite_category
        self.favourite_ad_type = favourite_ad_type
        self.place_and_time = place_and_time

        places = []
        for x in range(0, 20):
            places.append(place_and_time[x])
        places_counter = Counter(places)
        self.favourite_place = places_counter.most_common(1)[0][0]

        # Nastavení rozmezí pro sociální třídy
        if self.weekly_income <= 60: self.money_class = "Low"
        elif self.weekly_income > 60 and self.weekly_income <= 120: self.money_class = "Middle"
        else: self.money_class = "High"


class Food:
    def __init__(self, group, money_class, fav_meal):
        self.group = group
        self.group_size = len(group)
        self.money_class = money_class
        self.favourite_category = fav_meal

    def print_food(self):
        if self.group_size == 0: print("\t0 people in {0} class preffering {1}." .format(self.money_class, self.favourite_category))
        else:
            money_sum = 0
            quality_sum = 0
            for person in self.group:
                money_sum += person.weekly_income
                quality_sum += person.preffered_quality
            price = (money_sum / self.group_size) / 7
            quality = quality_sum / self.group_size
            print("\t{0} people - {1} for {2} class: price - {3} EUR, quality - {4} ({5} EUR)." 
            .format(self.group_size, self.favourite_category, self.money_class, round(price, 2), round(quality, 2), Food.food_cost(quality)))
            value = (price / quality) * self.group_size
            comparison.append((self.favourite_category, self.money_class, value, self.group_size, self.group))

    def food_cost(q):
        cost = 0
        if q <= 0.11: cost = 2
        elif q > 0.11 and q <= 0.22: cost = 3
        elif q > 0.22 and q <= 0.33: cost = 4
        elif q > 0.33 and q <= 0.44: cost = 5
        elif q > 0.44 and q <= 0.55: cost = 6
        elif q > 0.55 and q <= 0.66: cost = 7
        elif q > 0.66 and q <= 0.77: cost = 8
        elif q > 0.77 and q <= 0.88: cost = 9
        else: cost = 10
        return cost

# --- Program ---

people_id = []
comparison = []

people_italy_low = []
people_italy_mid = []
people_italy_high = []

people_asia_low = []
people_asia_mid = []
people_asia_high = []

people_czechia_low = []
people_czechia_mid = []
people_czechia_high = []

italian_preffered_ad = []
asian_preffered_ad = []
czech_preffered_ad = []

italian_preffered_place = []
asian_preffered_place = []
czech_preffered_place = []

# Reads CSV file (first row with column names needs to be deleted)
with open('DEMOGRAPHY_100.csv', mode='r', encoding='utf-8') as file:
    reader = csv.reader(file)
    for row in reader:
        person = Person(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7], 
                        (row[8], row[9], row[10], row[11], row[12], row[13], row[14],    # 0-8
                         row[15], row[16], row[17], row[18], row[19],  row[20], row[21], # 8-16
                         row[22], row[23], row[24], row[25], row[26], row[27], row[28])) # 16-24
        
        if person.id not in people_id:
            people_id.append(person.id)
            if person.favourite_category == "Italian cuisine":
                italian_preffered_ad.append(person.favourite_ad_type)
                italian_preffered_place.append(person.favourite_place)
                if person.money_class == "Low":
                    people_italy_low.append(person)
                elif person.money_class == "Middle":
                    people_italy_mid.append(person)
                elif person.money_class == "High":
                    people_italy_high.append(person)

            elif person.favourite_category == "Asian cuisine":
                asian_preffered_ad.append(person.favourite_ad_type)
                asian_preffered_place.append(person.favourite_place)
                if person.money_class == "Low":
                    people_asia_low.append(person)
                elif person.money_class == "Middle":
                    people_asia_mid.append(person)
                elif person.money_class == "High":
                    people_asia_high.append(person)

            elif person.favourite_category == "Czech cuisine":
                czech_preffered_ad.append(person.favourite_ad_type)
                czech_preffered_place.append(person.favourite_place)
                if person.money_class == "Low":
                    people_czechia_low.append(person)
                elif person.money_class == "Middle":
                    people_czechia_mid.append(person)
                elif person.money_class == "High":
                    people_czechia_high.append(person)
            else: pass
        else: pass

# FOOD
meal = "italian meal"
italy_low_food = Food(people_italy_low, "low", meal)
italy_mid_food = Food(people_italy_mid, "middle", meal)
italy_high_food = Food(people_italy_high, "high", meal)

meal = "asian meal"
asia_low_food = Food(people_asia_low, "low", meal)
asia_mid_food = Food(people_asia_mid, "middle", meal)
asia_high_food = Food(people_asia_high, "high", meal)

meal = "czech meal"
czechia_low_food = Food(people_czechia_low, "low", meal)
czechia_mid_food = Food(people_czechia_mid, "middle", meal)
czechia_high_food = Food(people_czechia_high, "high", meal)

meal = None

print("\nTotal number of customers: " + str(len(people_id)))

print("\n\n--- FOOD ---")

print("\nITALIAN CUISINS: ")
italy_low_food.print_food()
italy_mid_food.print_food()
italy_high_food.print_food()

print("\nASIAN CUISINS: ")
asia_low_food.print_food()
asia_mid_food.print_food()
asia_high_food.print_food()

print("\nCZECH CUISINS: ")
czechia_low_food.print_food()
czechia_mid_food.print_food()
czechia_high_food.print_food()

print("\n\n3 meals with biggest potential are:\t[(price / quality) * number of customers]")
top1 = None
top2 = None
top3 = None
for group in comparison:
    if top1 == None or group[2] > top1[2]:
        top3 = top2
        top2 = top1
        top1 = group
    elif (top2 == None or group[2] > top2[2]) and top1[2] > group[2]:
        top3 = top2
        top2 = group
    elif (top3 == None or group[2] > top3[2]) and top2[2] > group[2]:
        top3 = group

print("TOP 1:\tCategory: {0}\n\tClass: {1}\n\tValue: {2}\n\tNumber of customers: {3}" .format(top1[0], top1[1], round(top1[2], 2), top1[3]))
print("\nTOP 2:\tCategory: {0}\n\tClass: {1}\n\tValue: {2}\n\tNumber of customers: {3}" .format(top2[0], top2[1], round(top2[2], 2), top2[3]))
print("\ntop 3:\tCategory: {0}\n\tClass: {1}\n\tValue: {2}\n\tNumber of customers: {3}" .format(top3[0], top3[1], round(top3[2], 2), top3[3]))

# ADS
fav_ads_italy = Counter(italian_preffered_ad)
fav_ads_asia = Counter(asian_preffered_ad)
fav_ads_czech = Counter(czech_preffered_ad)

top3_ads_italy = fav_ads_italy.most_common(3)
top3_ads_asia = fav_ads_asia.most_common(3)
top3_ads_czech = fav_ads_czech.most_common(3)

fav_places_italy = Counter(italian_preffered_place)
fav_places_asia = Counter(asian_preffered_place)
fav_places_czech = Counter(czech_preffered_place)

top3_places_italy = fav_places_italy.most_common(3)
top3_places_asia = fav_places_asia.most_common(3)
top3_places_czech = fav_places_czech.most_common(3)

print("\n\n--- ADVERTISEMENT ---")
print("\nItalian cuisine ads and places:")
print("\tAds:")
for ad in top3_ads_italy:
    print("\t\t{0} ({1}) - {2}%." .format(ad[0], ad[1], round((ad[1] / len(italian_preffered_ad)) * 100, 1)))
print("\tPlaces:")
for place in top3_places_italy:
    print("\t\t{0} ({1}) - {2}%." .format(place[0], place[1], round((place[1] / len(italian_preffered_place)) * 100, 1)))
print("\nAsian cuisine ads and places:")
print("\tAds:")
for ad in top3_ads_asia:
    print("\t\t{0} ({1}) - {2}%." .format(ad[0], ad[1], round((ad[1] / len(asian_preffered_ad)) * 100, 1)))
print("\tPlaces:")
for place in top3_places_asia:
    print("\t\t{0} ({1}) - {2}%." .format(place[0], place[1], round((place[1] / len(asian_preffered_place)) * 100, 1)))
print("\nCzech cuisine ads and places:")
print("\tAds:")
for ad in top3_ads_czech:
    print("\t\t{0} ({1}) - {2}%." .format(ad[0], ad[1], round((ad[1] / len(czech_preffered_ad)) * 100, 1)))
print("\tPlaces:")
for place in top3_places_czech:
    print("\t\t{0} ({1}) - {2}%." .format(place[0], place[1], round((place[1] / len(czech_preffered_place)) * 100, 1)))

ads_meal_top1 = []
ads_meal_top2 = []
ads_meal_top3 = []

places_meals_top1 = []
places_meals_top2 = []
places_meals_top3 = []

print("\n\nAds for TOP 3 meals:")
for x in range(0, len(top1[4]) - 1):
    ads_meal_top1.append(top1[4][x].favourite_ad_type)
    places_meals_top1.append(top1[4][x].favourite_place)
for x in range(0, len(top2[4]) - 1):
    ads_meal_top2.append(top2[4][x].favourite_ad_type)
    places_meals_top2.append(top2[4][x].favourite_place)
for x in range(0, len(top3[4]) - 1):
    ads_meal_top3.append(top3[4][x].favourite_ad_type)
    places_meals_top3.append(top3[4][x].favourite_place)

fav_ads_meals_top1 = Counter(ads_meal_top1)
fav_ads_meals_top2 = Counter(ads_meal_top2)
fav_ads_meals_top3 = Counter(ads_meal_top3)

top3_ads_meal_top1 = fav_ads_meals_top1.most_common(3)
top3_ads_meal_top2 = fav_ads_meals_top2.most_common(3)
top3_ads_meal_top3 = fav_ads_meals_top3.most_common(3)

fav_places_meals_top1 = Counter(places_meals_top1)
fav_places_meals_top2 = Counter(places_meals_top2)
fav_places_meals_top3 = Counter(places_meals_top3)

top3_places_meals_top1 = fav_places_meals_top1.most_common(3)
top3_places_meals_top2 = fav_places_meals_top2.most_common(3)
top3_places_meals_top3 = fav_places_meals_top3.most_common(3)

print("\nTop 1 meal:")
print("\tAds:")
for ad in top3_ads_meal_top1:
    print("\t\t{0} ({1}) - {2}%." .format(ad[0], ad[1], round((ad[1] / len(ads_meal_top1)) * 100, 1)))
print("\tPlaces:")
for place in top3_places_meals_top1:
    print("\t\t{0} ({1}) - {2}%." .format(place[0], place[1], round((place[1] / len(places_meals_top1)) * 100, 1)))
print("Top 2 meal:")
print("\tAds:")
for ad in top3_ads_meal_top2:
    print("\t\t{0} ({1}) - {2}%." .format(ad[0], ad[1], round((ad[1] / len(ads_meal_top2)) * 100, 1)))
print("\tPlaces:")
for place in top3_places_meals_top2:
    print("\t\t{0} ({1}) - {2}%." .format(place[0], place[1], round((place[1] / len(places_meals_top2)) * 100, 1)))
print("Top 3 meal:")
print("\tAds:")
for ad in top3_ads_meal_top3:
    print("\t\t{0} ({1}) - {2}%." .format(ad[0], ad[1], round((ad[1] / len(ads_meal_top3)) * 100, 1)))
print("\tPlaces:")
for place in top3_places_meals_top3:
    print("\t\t{0} ({1}) - {2}%." .format(place[0], place[1], round((place[1] / len(places_meals_top3)) * 100, 1)))


input("\nPress key to end the program!")