# liste
# secvente de initializare
# [if .. else x for x in colectie if ...]
# modificarile unei liste
# metode care modifica lista la nivel de element
# metode la nivel de pozitie
# append(elem) -> adauga un element la finalul listei
# extend(colectie) -> adauga elementele din colectie (unul cate unul) la finalul listei
# remove(valoare) -> elimina prima aparitie a  valorii din lista (ValueError daca nu exista)
# in 

# ls = ["un"]
# ls.append("doi")
# print(ls)
# ls.extend("trei") # -> adauga element cu element fiecare caracter in parte
# print(ls)

# amintim

# print(id(ls))
# ls = ls + ["patru"] # nu se modifica valoare lui ls, ci se creeaza un ob nou
# print(id(ls))
# ls.append("patru")
# print (ls)

# la nivel de pozitie:
# metode
# pop(i) -> elimina elementul de pe pozitia i (sau ultimul daca nu se transmite i)
#           si retruneaza elementul eliminat (eroare daca i nu este corect)
# insert(i, elem) -> daca i iese din limita adauga la final
# ls[i] = x
# clear()
# se poate medifica lista folosind felieri:
"""
ls[i:j] = secventa
ls[i:j:k] = secventa de aceeasis lungime
del ls
del ls[i : j]
del ls[i : j : k]
"""
# ls = [2, 6, 7, 8, 9]
# ls[1:3] = [11, 12, 13, 14, 15]
# print(ls) # inlocuieste felia ls[1] si ls[2] cu elem 11, 12,..., 15

# ls[1:2] = [] # sterge ls[1]
# print(ls)

# #pop(i) -> ls[i:i + 1]=[]
# #insert(i, elem) -> ls[i:i] = [elem]

# ls = [2, 3, 4, 5, 6]
# ls[::2] = [0, 0] # [0] * (len(ls) + 1) // 2 -> de aceeasi lungime
# = [0, 0] attenmp to assign sequence of size 2 to extended slice of size 3
# EXC: data o lista, sa se elimine 0 din lista:
# ls = [4, 1, 0, 0, 0, 3, 0, 9] # ls=[int(x) for x in input().split()]
# var1:
# while 0 in ls:
#    ls.remove(0) # la fiecare stergere + test de in ia lista de la capat
# print(ls)
# var 2 - cautam pozitiile pe care apare 0

# i = 0
# while i < len(ls):
#     if ls[i] == 0:
#         del ls[i] # ls.pop(i)
#     else:
#         i += 1
# print(ls)

# # var 3: cu index:
# ls = [4, 1, 0, 0, 0, 3, 0, 9]
# print(ls)

# i = 0
# try:
#     while True:
#         poz = ls.index(0, i) # index(elem, start, end)
#         del ls[poz]
#         i = poz
# except:
#     pass
# print (ls)

# # var 4:
# ls = [4, 1, 0, 0, 0, 3, 0, 9]
# ls = [x for x in ls if x != 0] # creeaza o lista noua, nu modifica ls
# ls[:] = [x for x in ls if x != 0] # scrie in ls