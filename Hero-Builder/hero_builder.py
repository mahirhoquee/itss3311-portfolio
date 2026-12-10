#========================================================================================================================================
#A7: Hero Builder Part 3 -- Crash-Proof & tested
#Student: Mahir Hoque
#Date: Nov 4th 2026
#File: hero_builder_part3.py
#
#Description:
#Makes Hero Builder crash-proof with exceptions and
#assertions, and proves it with plain assert tests.
#Uses: try/except/else/finally, raise, assert, file I/O
#========================================================================================================================================
import re
# Debug Note:
# Bug: I used total instead of rounds in print_report().
# How I found it: I found the mistake while reviewing my code.
# How I fixed it: I changed {total} to {rounds} so the
# report displays the correct number of rounds.
import random
SAVE_FILE = "hero_save.txt"
def create_hero(name, role="Fighter"):
    return name + " the " + role
def roll_damage(weapon, bonus=0):
    assert bonus >= 0, "Bonus can't be negative"
    base = random.randint(1, 10)
    total = base + bonus
    message = weapon + " deals " + str(base) + " + " + str(bonus) + " bonus = " + str(total) + " damage! "
    return total, message
def level_up(current_level, xp_earned=50):
    xp_needed = current_level * 100
#Checks if the player earned enough XP to move up a level
    if xp_earned>=xp_needed:
        return current_level + 1 
    else:
        return current_level
def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))
def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}[0-9]{3}", code))
def is_valid_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+",email))
def get_level():
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            if level< 1 or level > 20:
                raise ValueError("Level out of range")
            return level
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")
def get_rounds(): 
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError("Rounds can't be negative")
            return rounds
        except ValueError:
            print ("Invalid rounds. Enter a whole number, 0 or more")
def average_damage(total, rounds):
    assert total >= 0, "Total damage can't be negative"
        # Assert checks for a bug because damage should never be negative
    try: 
        return total / rounds
    except ZeroDivisionError:
        return 0
def load_hero(filename):
    hero = None
    try:
        with open(filename, "r") as f:
            line = f.read().strip()
        name, role, hero_id, email = line.split(",")
    except FileNotFoundError:
        print("No saved hero found. Using guest hero.")
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
    else:
        hero = {"name": name, "role": role}
    finally:
        print("Guild records check complete.")
    return hero
def run_battle(weapon, bonus, rounds):
    total = 0
    for n in range(1, rounds + 1):
        damage, message = roll_damage(weapon, bonus)
        print(f"Round {n}: {message}")
        total += damage
    return total
def print_report(hero, level, rounds, total, average, new_level):
    print()
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")
def test_average_normal():
    assert average_damage(30, 3) == 10
def test_average_zero_rounds():
    assert average_damage(25, 0) == 0
def test_average_negative_total():
    raised = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        raised = True
    assert raised, "Negative total should have raised AssertionError"
def test_level_up():
    assert level_up(1, 100) == 2
    assert level_up(1, 50) == 1
def run_tests():
    test_average_normal()
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up()
    print("All tests passed!")
    print()
def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero(SAVE_FILE)
    if hero is None:
        hero = {"name": "Guest", "role": "Warrior"}
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    total = run_battle ("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total*10)
    print_report(hero, level, rounds, total, average, new_level)
main()   
