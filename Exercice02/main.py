students = {
    "Alice": {"Mathematiques": 90, "Francais": 80, "Histoire": 95},
    "Bob": {"Mathematiques": 75, "Francais": 85, "Histoire": 70},
    "Charlie": {"Mathematiques": 88, "Francais": 92, "Histoire": 78},
}
notes = []
name = input("Entrez le nom de l’étudiant : ")
if name not in students:
    print(f"L'étudiant {name} n'existe pas dans la liste.")
else:
    print(f"Notes de {name} :")
    for m in students[name]:
        note = students[name][m]
        print(f"{m} : {note}")
        notes.append(note)
    print(f"Moyenne de {name} : {sum(notes)/len(notes)}")
