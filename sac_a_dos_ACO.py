import random
import numpy as np

# ---------------------------------------------------------------
# Données du problème du sac à dos (exemple, tu peux les changer)
# ---------------------------------------------------------------
valeurs = [10, 5, 15, 7, 6, 18, 3]   # Vi : valeur de chaque objet
poids   = [2, 3, 5, 7, 1, 4, 1]      # pi : poids de chaque objet
capacite = 15                        # C  : capacité du sac
n = len(valeurs)

# "Distance" entre objets : d(i, j) = poids_j / valeur_j
# (petite distance = objet intéressant : léger et de grande valeur)
distance_matrix = [[poids[j] / valeurs[j] for j in range(n)] for i in range(n)]

# Matrice des phéromones entre les objets
pheromone_matrix = np.ones((n, n)) / 10

# Paramètres de l'algorithme ACO
num_ants = 20
taux_evaporation = 0.5
depot_pheromones = 1.0
alpha = 1.0
beta = 2.0


# Valeur totale d'une solution (liste d'objets choisis)
def calculer_valeur_totale(solution):
    return sum(valeurs[i] for i in solution)


# Poids total d'une solution
def calculer_poids_total(solution):
    return sum(poids[i] for i in solution)


# Fonction pour effectuer le tour d'une fourmi (construction d'une solution)
def tour_de_fourmi():
    # La fourmi part d'un objet au hasard (qui doit tenir dans le sac)
    possibles = [i for i in range(n) if poids[i] <= capacite]
    objet_depart = random.choice(possibles)
    solution = [objet_depart]
    poids_actuel = poids[objet_depart]

    while True:
        objet_actuel = solution[-1]
        # Candidats : objets pas encore pris ET qui rentrent encore dans le sac
        candidats = [j for j in range(n)
                     if j not in solution and poids_actuel + poids[j] <= capacite]
        if len(candidats) == 0:
            break  # plus rien ne rentre : la fourmi s'arrête
        probabilites = calculer_probabilites(objet_actuel, candidats)
        prochain_objet = choisir_prochain_objet(probabilites)
        solution.append(prochain_objet)
        poids_actuel += poids[prochain_objet]

    return solution


# Fonction pour calculer les probabilités de choisir chaque objet candidat
def calculer_probabilites(objet_actuel, candidats):
    valeurs_pheromones = pheromone_matrix[objet_actuel]
    probabilites = []

    for objet in candidats:
        distance = distance_matrix[objet_actuel][objet]
        pheromone = valeurs_pheromones[objet]
        probabilite = (pheromone ** alpha) * ((1 / distance) ** beta)
        probabilites.append((objet, probabilite))

    total_prob = sum(prob for _, prob in probabilites)
    probabilites = [(objet, prob / total_prob) for objet, prob in probabilites]

    return probabilites


# Fonction pour choisir le prochain objet en fonction des probabilités (roulette)
def choisir_prochain_objet(probabilites):
    rand = random.random()
    prob_cumulative = 0

    for objet, prob in probabilites:
        prob_cumulative += prob
        if rand <= prob_cumulative:
            return objet
    return probabilites[-1][0]  # sécurité (arrondis)


# Fonction pour mettre à jour les niveaux de phéromones
def mettre_a_jour_pheromones(solutions):
    global pheromone_matrix
    # 1) Évaporation
    pheromone_matrix *= (1 - taux_evaporation)

    # 2) Dépôt : plus la valeur de la solution est grande, plus on dépose
    for solution in solutions:
        valeur = calculer_valeur_totale(solution)
        for i in range(len(solution) - 1):
            pheromone_matrix[solution[i]][solution[i + 1]] += depot_pheromones * valeur / sum(valeurs)


# Fonction principale de l'ACO pour le sac à dos
def colonie_de_fourmis(nb_fourmis, nb_iterations):
    meilleure_solution = None
    meilleure_valeur = 0

    for iteration in range(nb_iterations):
        solutions_fourmis = [tour_de_fourmi() for _ in range(nb_fourmis)]
        mettre_a_jour_pheromones(solutions_fourmis)

        meilleure_actuelle = max(solutions_fourmis, key=calculer_valeur_totale)
        valeur_actuelle = calculer_valeur_totale(meilleure_actuelle)

        if valeur_actuelle > meilleure_valeur:
            meilleure_solution = meilleure_actuelle
            meilleure_valeur = valeur_actuelle

    return meilleure_solution


# Paramètres de l'ACO
nb_iterations_aco = 100

# Appliquer l'algorithme de colonie de fourmis
solution_finale = colonie_de_fourmis(num_ants, nb_iterations_aco)

# Représentation binaire de la solution
vecteur_binaire = [1 if i in solution_finale else 0 for i in range(n)]

# Afficher les résultats
print("Objets choisis (numéros) :", sorted(i + 1 for i in solution_finale))
print("Représentation binaire   :", vecteur_binaire)
print("Valeur totale            :", calculer_valeur_totale(solution_finale))
print("Poids total              :", calculer_poids_total(solution_finale), "/", capacite)
