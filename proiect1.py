import random
import matplotlib.pyplot as plt


def arunca_zar():
    return random.randint(1, 6)


def runda_joc():
    suma = arunca_zar() + arunca_zar()
    if suma == 7 or suma == 11:
        return 1
    return 0


def simuleaza_monte_carlo(n):
    castiguri = 0
    for _ in range(n):
        castiguri += runda_joc()
    return castiguri / n


def experimente_repetate(n, repetari=5):
    rezultate = []
    for _ in range(repetari):
        rezultate.append(simuleaza_monte_carlo(n))
    return rezultate


def genereaza_grafic_monte_carlo(valori_n):
    plt.figure(figsize=(10, 6))

    for i in range(3):
        probabilitati = []
        for n in valori_n:
            probabilitati.append(simuleaza_monte_carlo(n))
        plt.plot(valori_n, probabilitati, marker='o', label=f'Rularea {i + 1}')

    plt.xscale('log')
    plt.xlabel('Numar de simulari (N)')
    plt.ylabel('Probabilitate estimata')
    plt.title('Simulare Monte Carlo - Evolutia estimarii si convergenta')
    plt.axhline(y=8 / 36, color='r', linestyle='--', label='Probabilitate teoretica (0.222)')
    plt.legend()
    plt.grid(True, which="both", ls="--")
    plt.savefig('grafic_monte_carlo.png')
    plt.close()


def rulare_proiect_1():
    print("Protect 1: Monte Carlo")
    valori_n = [100, 1000, 10000, 100000]

    print("\nEstimari initiale pentru diferite valori ale lui N")
    for n in valori_n:
        p = simuleaza_monte_carlo(n)
        print(f"Pentru N = {n:<6} Probabilitate estimata: {p:.4f}")

    print("\nDemonstratie variatie (3 rulari repetate pentru acelasi N)")
    for n in [100, 10000]:
        rez = experimente_repetate(n, 3)
        print(f"Pentru N = {n:<6} Rezultate: {[round(x, 4) for x in rez]}")

    genereaza_grafic_monte_carlo(valori_n)
    print("\nGraficul a fost salvat cu succes ca 'grafi_monte_carlo.png'")


rulare_proiect_1()