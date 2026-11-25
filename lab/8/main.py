# 1

# a)
# text = input()

# dict_translate = {
#     ',': '',
#     '.': '',
#     ';': '',
#     ':': '',
#     '?': '',
# }

# table = str.maketrans(dict_translate)

# result = text.translate(table)

# print(result)

# b)
# word = input()
# # a -> b
# # e -> f
# # i -> j
# # o -> p
# # u -> v
# translate_table = str.maketrans("aeiou", "bfjpv")
# result = word.translate(translate_table)

# print (result)

# c)
# word = input()
# translate_table = str.maketrans("aeiou", "bfjpv", ";,.")
# result = word.translate(translate_table)

# print(result)

# d)
# text = input()

# translate_dict = {
#     "1": "unu",
#     "2": "doi",
#     "3": "trei",
#     "4": "patru",
# }

# translate_table = str.maketrans(translate_dict)
# result = text.translate(translate_table)

# print(result)

# 2)
# import re

# users = {}
# count = 0

# with open("log.txt") as f:
#     for line in f:
#         m = re.search(r"(.+) \(.+@.+\) \[(.+)\]", line)
#         if m:
#             count += 1
#             name = m.group(1)
#             date = m.group(2)
#             if m not in users:
#                 users[name] = []
#             users[name].append(date)

# with open("out_logs.txt", "w") as w:
#     for user in users:
#         w.write(user + ": " + "; ".join(users[user]) + "\n")

# 3)

# from datetime import datetime

# now = datetime.now()
# lines_out = []
# with open("input_event.txt", "r") as fin:
#     for line in fin:
#         line = line.strip()
#         if not line:
#             continue
#         name, date_str = [element.strip() for element in line.split(',', 1)]
#         # print(name, date_str)
#         event = datetime.strptime(date_str, "%d-%m-%Y %H:%M")
#         # print(name, event)
#         formatted = event.strftime("%d/%m/%Y %H:%M")
#         # print(name, formatted)
#         if event < now:
#             out = "Eveniment trecut"
#         else:
#             out = f"Zile pana la eveniment: {(event-now).days}"
#         lines_out.append(f"{name} - {formatted} - {out}")

# with open("raport_event.txt", "w") as fout:
#     fout.write("\n".join(lines_out))

# 4)

from datetime import datetime, timedelta

# fisier de intrare: datele din enunt + o linie in plus (Elena Dumitru),
# adaugata doar ca sa apara o suprapunere reala in raport
with open("rezervari.txt", "w") as f:
    f.write("""Maria Popescu, 20-11-2024, 18:00, 120
Ion Ionescu, 19-11-2024, 20:30, 90
Ana Georgescu, 20-11-2024, 12:00, 60
Alex Marin, 18-11-2024, 21:00, 150
Elena Dumitru, 20-11-2024, 19:00, 60
""")

now = datetime.now()   # pentru a testa alt moment: now = datetime(2024, 11, 19, 12, 0)

# 1. citim rezervarile si calculam ora de final
reservations = []
with open("rezervari.txt", "r") as fin:
    for line in fin:
        line = line.strip()
        if not line:
            continue
        name, date_str, time_str, duration = [p.strip() for p in line.split(",")]
        start = datetime.strptime(f"{date_str} {time_str}", "%d-%m-%Y %H:%M")
        end = start + timedelta(minutes=int(duration))
        reservations.append({"name": name, "start": start, "end": end})

# 2. construim raportul
lines_out = []
for i, r in enumerate(reservations):
    # statusul fata de momentul curent
    if now < r["start"]:
        status = "Eveniment viitor"
    elif now < r["end"]:
        status = "Eveniment in desfasurare"
    else:
        status = "Eveniment trecut"

    # doua intervale se suprapun daca fiecare incepe inainte ca celalalt sa se termine
    # (o rezervare care se termina exact cand incepe alta NU se suprapune)
    overlaps = [
        o["name"]
        for j, o in enumerate(reservations)
        if i != j and r["start"] < o["end"] and o["start"] < r["end"]
    ]

    # ora de final se afiseaza doar ca HH:MM, cu exceptia cazului in care cade in alta zi
    if r["end"].date() == r["start"].date():
        end_str = r["end"].strftime("%H:%M")
    else:
        end_str = r["end"].strftime("%d/%m/%Y %H:%M")

    out = f"{r['name']} - {r['start'].strftime('%d/%m/%Y %H:%M')} - {end_str} - {status}"
    if overlaps:
        out += " - Suprapuneri cu: " + ", ".join(overlaps)
    lines_out.append(out)

with open("raport_rezervari.txt", "w") as fout:
    fout.write("\n".join(lines_out) + "\n")

print("\n".join(lines_out))

