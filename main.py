import random
import time

hp = 100
filters = 150
patrons = 60
energy_player = 50
count_event = random.randint(3, 20)
base_list_event = ["тихо", "мутант", "радиация", "буря", "бандиты", "тайник"]

list_event = []
for i in range(count_event):
    list_event.append(random.choice(base_list_event))

for event in list_event:
    if event == "мутант":
        hp -= random.randint(1, 10)
        energy_player -= random.randint(1, 10)
        patrons -= random.randint(1, 10)
        filters -= random.randint(1, 2)
    elif event == "тихо":
        energy_player += random.randint(1, 10)
        filters -= random.randint(1, 5)
        filters += random.randint(1, 5)
        hp += random.randint(1, 10)
    elif event == "радиация":
        filters -= random.randint(1, 5)
        hp -= random.randint(1, 10)
    elif event == "буря":
        filters -= random.randint(1, 2)
        energy_player -= random.randint(1, 10)
    elif event == "бандиты":
        patrons -= random.randint(1, 10)
        hp -= random.randint(1, 10)
    elif event == "тайник":
        patrons += random.randint(1, 10)
        filters += random.randint(1, 10)
    if filters <= 0 or hp <= 0:
        print("Извините, вы погибли")
        break

    print(event, "HP:", hp, "Фильтры:", filters, "Патроны:", patrons)
print("*" * 15)
# time.sleep(2)

