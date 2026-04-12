import sys
import math

def usage():
    with open('README/usage.txt', 'r') as f:
        print(f.read())
    exit(0)

def h_letter():
    a = 0
    b = 5000
    h = (b - a) / 10000
    return h

def f(x, n):
    if x == 0:
        return 1
    resultat = 1
    for k in range(0, n + 1):
        resultat = resultat * (math.sin(x / 2 * k + 1) / (x / 2 * k + 1))
    return resultat

def midpoint(n):
    h = h_letter()
    x = h / 2
    somme = 0
    while (x < 5000):
        somme += f(x, n)
        x += h
    return h * somme

def trapezoidal(n):
    h = h_letter()
    x = h
    somme = (f(0, n) + f(5000, n)) / 2
    while (x < 5000):
        somme += f(x, n)
        x += h
    trap = h * somme
    return trap

def simpson(n):
    h = h_letter()
    x = h
    somme = f(0, n) + f(5000, n)
    while (x < 5000):
        if (x / h) % 2 == 1:
            somme += 4 * f(x, n)
        if (x / h) % 2 == 0:
            somme += 2 * f(x, n)
        x = x + h
    sim = (h / 3) * somme
    return sim

def main():
    if len(sys.argv) == 2 and sys.argv[1] == "-h":
        usage()


        exit(0)
    print("Bad usage !", file=sys.stderr)
    exit(84)

main()
