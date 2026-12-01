import random


# Fonction à maximiser : f(x) = -x^2 + 4x, x dans [-5, 5]
def f(x):
    return -x ** 2 + 4 * x


def pso(n, nb_iterations, w=0.8, c2=2, c3=2, xmin=-5, xmax=5, vmin=-1, vmax=1):
    # --- Initialisation (question 2.a) ---
    x = [random.uniform(xmin, xmax) for _ in range(n)]   # positions
    v = [random.uniform(vmin, vmax) for _ in range(n)]   # vitesses
    pbest = x[:]                                         # meilleures positions personnelles
    gbest = max(pbest, key=f)                            # meilleure position globale

    # --- Boucle principale (question 2.c) ---
    for iteration in range(nb_iterations):
        for i in range(n):
            r1, r2 = random.random(), random.random()
            v[i] = w * v[i] + c2 * r1 * (pbest[i] - x[i]) + c3 * r2 * (gbest - x[i])
            x[i] = x[i] + v[i]
            x[i] = max(xmin, min(xmax, x[i]))            # rester dans [-5, 5]

            if f(x[i]) > f(pbest[i]):                    # maximisation
                pbest[i] = x[i]

        gbest = max(pbest, key=f)

    return gbest, f(gbest)


meilleur_x, meilleure_valeur = pso(n=20, nb_iterations=50)
print("Meilleur x trouvé :", meilleur_x)
print("f(x) =", meilleure_valeur)
