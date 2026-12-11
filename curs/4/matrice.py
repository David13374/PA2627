# matrice - lista de liste
# citirea unei matrice:
"""
2 3
4 6 7
11 12 9
"""

# a = []
# n, m = [int(x) for x in input().split()]
# for i in range(n): #linie cu linie
#     linie = [int(x) for x in input().split()]
#     a.append(linie)
# print(a) #[[4, 6, 7], [11, 12, 9]]

# a = [linie for i in range(n)]
# n, m = [int(x) for x in input().split()]
# a = [ [int(x) for x in input().split()] for i in range(n)]
# print(a)

# a = [[2, 3, 4], [5, 6, 7]]
# b = [[5, 6, 7], [8, 1, 3]]

# s = [ [a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]

# print (s)

# # varianta: copiem a om s, apoi il adunam pe b

# # s = a # atribuire -> s si a refera acelasi obiect
# # s[0][0] = a[0][0] + b[0][0] -> se modifica si a
# ls = [5, 6, 7, 8]
# ls1 = ls.copy() # copie a listei

# ls[0] = 12
# print(ls, ls1)

# s = a.copy() # copiere de referinte/superficiala, s[0] si a[0] refera acelasi obiect
# s[0][0] = a[0][0] + b[0][0]
# print(s)
# print(a)

# import copy

# s = copy.deepcopy(a) # nume_modul.nume_functie

# s[0][0] = a[0][0] + b[0][0]
# print(s)
# print(a)

# parcurgere cu indici a[i][j]
# parcurge element cu element:

# for linie in a:
#     for el in linie:
#         print(el, end= " ")
#     print()
# sortare
# sorted(ls) -> returneaza o lista noua
# ls.sort()
# a = [[3, 5, 6], [1, 7, 8], [2, 6, 8]]
# a.sort() # listele se compara element cu element
# #           => matrice cu prima coloana ordonata (prin interschimbare de linii)
# print(a) 

# ls = [1, 3]
# ls1 = [1, 3] # alt obiect
# print(ls == ls1, ls is ls1) # True False
# s = "abc"
# s1 = "abc" # acelasi obiect
# print(s == s1, s is s1) # True True