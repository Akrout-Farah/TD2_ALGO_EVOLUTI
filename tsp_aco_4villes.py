import itertools

# ---------------------------------------------------------------
# Exercice 1 : ACO sur un TSP à 4 villes, calcul EXACT (sans tirage au sort)
# - 4 fourmis (une par ville de départ)
# - on calcule la probabilité de chacun des 6 parcours de chaque fourmi,
#   puis la quantité moyenne (espérance) de phéromone déposée
# ---------------------------------------------------------------
villes = ["A", "B", "C", "D"]
distances = {("A", "B"): 6, ("A", "C"): 5, ("A", "D"): 8,
             ("B", "C"): 4, ("B", "D"): 4, ("C", "D"): 5}
aretes = list(distances.keys())
Q = 20


def cle(i, j):
    """Arête non orientée : (A,B) et (B,A) sont la même arête."""
    return (i, j) if (i, j) in distances else (j, i)


def dist(i, j):
    return distances[cle(i, j)]


def probabilites_suivante(tau, alpha, beta, ville_actuelle, candidats):
    """p_ij = tau^alpha * (1/d)^beta / somme sur les candidats"""
    poids = {c: tau[cle(ville_actuelle, c)] ** alpha * (1 / dist(ville_actuelle, c)) ** beta
             for c in candidats}
    total = sum(poids.values())
    return {c: poids[c] / total for c in candidats}


def tous_les_parcours(tau, alpha, beta, depart):
    """Liste de (parcours, probabilité, longueur) pour une fourmi qui part de 'depart'."""
    resultat = []
    autres = [v for v in villes if v != depart]
    for ordre in itertools.permutations(autres):
        parcours = [depart] + list(ordre)
        proba = 1.0
        for k in range(3):
            actuelle = parcours[k]
            candidats = [v for v in villes if v not in parcours[:k + 1]]
            proba *= probabilites_suivante(tau, alpha, beta, actuelle, candidats)[parcours[k + 1]]
        longueur = sum(dist(parcours[k], parcours[(k + 1) % 4]) for k in range(4))
        resultat.append((parcours, proba, longueur))
    return resultat


def une_iteration(tau, alpha, beta, rho):
    """Évaporation puis dépôt moyen Q/L sur les arêtes de chaque parcours."""
    nouveau = {e: (1 - rho) * tau[e] for e in aretes}
    proba_optimal = 0.0  # probabilité moyenne de trouver le meilleur cycle (L = 20)
    for depart in villes:
        for parcours, proba, longueur in tous_les_parcours(tau, alpha, beta, depart):
            for k in range(4):
                nouveau[cle(parcours[k], parcours[(k + 1) % 4])] += proba * Q / longueur
            if longueur == 20:
                proba_optimal += proba / 4
    return nouveau, proba_optimal


configurations = {"a": (1, 1), "b": (1, 5), "c": (5, 1)}   # (alpha, beta), tau0 = 1
tau0 = {e: 1.0 for e in aretes}

for nom, (alpha, beta) in configurations.items():
    for rho in (1e-3, 1e-2, 1e-1):
        tau1, p1 = une_iteration(tau0, alpha, beta, rho)
        tau2, p2 = une_iteration(tau1, alpha, beta, rho)
        print(f"\nConfig ({nom}) alpha={alpha} beta={beta} rho={rho}")
        print("  tau apres iteration 1 :", {a + b: round(v, 3) for (a, b), v in tau1.items()})
        print("  tau apres iteration 2 :", {a + b: round(v, 3) for (a, b), v in tau2.items()})
        print("  proba depuis A (iter 2):", {c: round(p, 3) for c, p in
              probabilites_suivante(tau1, alpha, beta, "A", ["B", "C", "D"]).items()})
        print(f"  proba de trouver le cycle optimal : iter1 = {p1:.3f} ; iter2 = {p2:.3f}")
