"""
FUNCTII
"""
# functii predefinite
# import math
# x = math.sqrt(9)

# from math import sqrt
# x = sqrt(9)
# print(x)
"""
def nume(param formali):
    corp
"""

# def f(x, y, z):
#     return 2 * x, 3 * x, 4 * x  # o fct poate returna mai multe valori

# t = f(1, 2, 3)
# print(type(t)) # tuple

# a, b, c = f(1, 2, 3) # unpacking
# print (a, b, c)

# a, *b = f(1, 2, 3)
# print(a, b)

# daca nu returneaza nimic explicit -> implicit returna None
# ls = [7, 1, 2]
# ls = ls.sort() # ls.sort() -> modifica ls, nu il returneaza
# print(ls)

# parametrii se transmit prin atribuire
# param_formal = param_actual (cu care a fost apelat)
# param_formal apare ca variabila locala in functie
# dupa apel raman vizibile doar modificarile facute asupra valorii param ( daca este mutabil )

# def f(x):
#     x = x + 1
#     print (x)

# x = 10
# f(x)
# print(x)

# def f(lista):
#     # lista[:] = [0] * 10
#     lista = [0] * 10

# ls = []
# f(ls)
# print(ls)

# def f(lista):
#     lista.extend([0] * 10)

# ls = []
# f(ls)
# print(ls)

# se transmite prin val referinta catre obiect

# tipuri de param
# 1. obligatorii > trebuie sa primeasca valoare la apel
# pot primii val prin pozitie sau prin nume sau combinat ( prin pozitie primii )
# prim pozitie ( al i-lea parma formal = al i-lea param actual )
# def f(x, y, z):
#     return 2 * x, 3 * x, 4 * x

# print(f(1, 2, 3))

# prin nume -> nu mai trebuie respectata ordinea

# print(f(y = 3, x = 2, z = 3)) # nume_param = valoare, exp: print (,.. sep = ",")

# print(f(1, z = 3, y = 2))

# param cu valoare implicita ( valoare care va fi folosita daca nu ii corespunde o valoare la apel )
# def f(x, y, z = 0, t = -1):
#     return x, y, z, t

# print(f(2, 4)) # z va folosi valorea implicita 0, iar t -1
# print(f(2, 4, t = 5)) # doar z va folosi val default

# se trec la final in antet
# numar variabil de parametrii
# se prefixeaza un param cu * -> aduna ca tuplu mai multi parametrii primiti la apel

# def f(*numere):
#     print(numere, type(numere))

# f(3, 4)
# f(3, 4, 5, 6, 7, 8)

# def g(lista): # un parametru
#     print(lista)
# g([3, 4])
#g(3, 4) -> incorect sunt 2 param
# f([3, 4])
# ls = [3, 4]
# f(*ls) # se despacheteaza elementele si se trimite unul cate unul
# print(*ls, sep = " ")
# m=[[1, 2], [3, 4]]
# print(*m, sep = "\n")

#exp: suma numerelor primite ca param care sunt din intervalul [a, b]
# def suma(*numere, a, b):
#    return sum(x for x in numere if a <= x <= b)

# suma numerelor date in intervalul [6, 7]
# suma(1, 8, 15, 2, 11, 7, 6, 10, a = 6, b = 10)
# param de dupa * se transmit obligatoriu cu nume

# domeniul de vizibilitate
# def f():
#     print(a)

# a = 7
# f()

"""
Cand se interogheaza valorea unei variabile, aceasta este cautata
dupa regula LEGB: in local, 
"""

"""
O variabila exista de la prima atribuire, in spatiul unde i se atribuie valoarea ( nu este cautata
in afara spatiului, ca la interogare )
"""

# def f():
#     a = 8
#     print(a)
#     print(locals())

# def g():
#     global a
#     a = 8
#     print(a)
#     print(locals())

# a = 10
# g()
# print(a)
# print(globals())
# Putem trimite unei functii ca param alta functie
# putem returna o functie

# functii generice

# import math
# def suma(*numere, fct): #suma fct(x) pentru x in numere
#     return sum(fct(x) for x in numere)
# print(suma(9, 49, 81, fct = math.sqrt))
# def f(x):
#     return x + 1

# print(suma(9, 49, 81, fct = f))
# print(suma(9, 49, 81, fct = lambda x : x ** 2)) # functie anonima lambda x: valoarea_returnata

# # Sortare - putem trimite cheie de comparare
# cuvinte = ["are", "carte", "apa", "casa", "alte"]

# sortat crescator dupa lungime
# rez = sorted(cuvinte, key=len) # cheie = functie ca un param
# in loc de comparare cuvinte[i] cu cuvinte[j]
# se compara key(cuvinte[i]) cu key(cuvinte[j])
# print(rez) # sortare stabila (in caz de egalitate se pastreaza ordinea din sirul initial)

# sortam crescator dupa lungime, si in caz de egalitate lexicografic

"""
Mai multe criterii de sortare:
var 1: sortam succesiv sirul intai dupa ultimul criteriu
"""

# rez = sorted(cuvinte)
# rez = sorted(rez, key = len)
# print(rez)

"""
var 2:
cheia dupa care se face sortarea - poate fi tuplu
x -> (len(x), x)
tuplu = (crit1, crit2)
"""

# def criteriu(x):
#     return len(x), x

# rez = sorted(cuvinte, key = lambda x: (len(x), x))

# map(functie, lista)
# ls = ["2", "3", "4"]
# ls = list(map(int, ls))
# print(ls)
# ls = list(map(lambda x: x + 1, ls))
# print(ls)

# ls = [-1, -4, 5, -2, 10]
# ls = list(filter(lambda x: x > 0, ls))
# print(ls)

# sa se sorteze lista de cuvinte dupa numarul de litere in comun cu un cuvant dat
cuv = "alt"
ls = ["alte", "mare", "tel", "un", "are"]
# se poate declara functie in functie, se poate returna functia
def prefix(c):
    def comun(x):
        return len(set(c)&set(x))
    return comun

cheie = prefix(cuv)
ls.sort(key=cheie)

print(ls)