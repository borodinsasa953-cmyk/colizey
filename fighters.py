from entity import Entity, Mag, Fighter, Player, Knight, Archer
from utils import colors

fighters = {
    "Маг": {
        "damage": 10,
        "speed": 5,
        "hp": 100,
        "attack_range": 10,
        "cooldown": 300,
        "class": Mag,
        "heigth": 50,
        "width": 50,
        "color": colors["GREEN"],
        "proj_speed": 22,
        "super_cooldown": 4000,
    },
    "Воин": {
        "damage": 13,
        "speed": 8,
        "hp": 120,
        "attack_range": 40,
        "cooldown": 200,
        "class": Knight,
        "heigth": 60,
        "width": 60,
        "color": colors["RED"],
        "super_cooldown": 4500,
        "proj_speed": 15,
    },
    "Лучник": {
        "damage": 4,
        "speed": 7,
        "hp": 90,
        "attack_range": 40,
        "cooldown": 210,
        "class": Archer,
        "heigth": 50,
        "width": 50,
        "color": colors["BLUE"],
        "super_cooldown": 6000,
        "proj_speed": 17,
    },
}


def create_fighter(name, x, y, player_name, controls, direction):
    stats = dict(fighters[name])
    damage = fighters[name]["damage"]
    hp = fighters[name]["hp"]
    cooldown = fighters[name]["cooldown"]
    attack_range = fighters[name]["attack_range"]
    speed = fighters[name]["speed"]
    cls = fighters[name]["class"]
    stats.pop("class")
    fighter = cls(
        x=x, y=y, name=player_name, controls=controls, direction=direction, **stats
    )
    return fighter
