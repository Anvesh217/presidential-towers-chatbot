import random
import json
from datetime import datetime, timedelta

USERS = [
    "John D", "Sarah M", "Kevin R", "Priya S", "Alex T",
    "Emily W", "Ravi K", "Maria L", "David P", "Anita G"
]

POST_TYPES = [
    "selling", "sublease", "looking_for_room", "service"
]

MATTRESS_ITEMS = [
    "queen mattress", "king mattress", "twin mattress",
    "bed frame", "sofa", "study table", "office chair"
]

SERVICES = [
    "cleaning service", "moving help", "cooking service",
    "laundry pickup", "pet sitting", "grocery delivery"
]

TOWERS = ["Tower 1", "Tower 2", "Tower 3", "Tower 4"]

def random_timestamp():
    days_ago = random.randint(1, 120)
    time = datetime.now() - timedelta(days=days_ago)
    return time.strftime("%Y-%m-%d %H:%M")

def generate_post():
    post_type = random.choice(POST_TYPES)
    user = random.choice(USERS)
    timestamp = random_timestamp()

    if post_type == "selling":
        item = random.choice(MATTRESS_ITEMS)
        price = random.randint(20, 200)
        tower = random.choice(TOWERS)
        message = f"Selling {item} for ${price}. Located in {tower}. DM if interested."

    elif post_type == "sublease":
        tower = random.choice(TOWERS)
        rent = random.randint(1200, 3000)
        message = (
            f"Subleasing 1B1B in {tower} from July 1 to Aug 31. "
            f"Fully furnished. Rent ${rent}/month. Message me."
        )

    elif post_type == "looking_for_room":
        budget = random.randint(800, 1800)
        message = (
            f"Looking for a room or shared space. Budget ${budget}. "
            "Prefer near downtown or PT."
        )

    else:  # service
        service = random.choice(SERVICES)
        message = f"Offering {service}. Affordable rates. Available weekends."

    return {
        "user": user,
        "timestamp": timestamp,
        "message": message
    }

def generate_dataset(n=1000):
    data = [generate_post() for _ in range(n)]
    with open("synthetic_posts.json", "w") as f:
        json.dump(data, f, indent=4)
    print(f"Generated {n} synthetic posts into synthetic_posts.json")

if __name__ == "__main__":
    generate_dataset()
