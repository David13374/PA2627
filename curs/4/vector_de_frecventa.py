# se da un vector cu cifre
# sa se afiseze frecventa fiecarei cifre in vector
# folosind vector de frecventa
# v = [4, 1, 5, 6, 7, 1, 1, 2, 8]
# fr = [0] * 10
# for x in v:
#     fr[x] += 1

# for i in range(10):
#     print(f"cifra {i} de {fr[i]} ori")

# se da o propozitie
# sa se afiseze cuvintele din propozitie cu frecventa lor

# fr = {} # dictionar cheie:valoare unde cheie -> nu este neaparat numar, 
# #         dar are asociat un cod numeric (hash) ->
# #         cheia trebuie sa fie imutabila

# prop = "unu doi un doi un trei"
# ls_cuvinte = prop.split()

# for x in ls_cuvinte:
#     if x in fr:
#         fr[x] += 1
#     else:
#         fr[x] = 1

# for x in fr:
#     print(f"cuvantul \"{x}\" apare de {fr[x]} ori")

# mult_cuv = set(ls_cuvinte)
# print(mult_cuv)