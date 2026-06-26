def descendentes(arvore):
    nome, filhos = arvore
    return [nome for nome, a in filhos] + \
           [desc for filho in filhos for desc in descendentes(filho)]

arvore = ("Maria", [("Joana", [("Lucio", []), ("João", [])]), ("Pedro", []), ("Patricia", [("Marina", [("Marcelo", []), ("Tomás", [])])]), ("Marcos", [])])

print(descendentes(arvore))