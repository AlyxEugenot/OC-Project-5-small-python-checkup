words = ["python", "programmation", "langage", "ordinateur", "apprentissage"]

print([(x, len([y for y in x if y in "aeiouy"])) for x in words])
