# 1
# def kvadrat(son):
#     return son*2
# print(kvadrat(7))

# 2
# def kub(son):
#     return son**3
# print(kub(12))

# 3
# import math

# def faktorial(son):
#     return math.factorial(son)
# print(faktorial(4))

# 4
# def juft_yoki_toq(son):
#     if son % 2 == 0:
#         return "juft son"
#     else:
#         return "toq son"
        

# print(juft_yoki_toq(12))
# print(juft_yoki_toq(9))

# 5
# import math 
# def ildiz(son):
#     return round(math.sqrt(son))
# print(ildiz(6))

# 6
# def katta(a,b):
#     return max(a,b)


# print(katta(5,9))

# 7
# def ortacha(a,b):
#     return (a+b)/2
# print(ortacha(10,5))

# 8

# def sonlar():
#     sonlars = []
#     son = int(input("qancha: "))
#     for i in range(1, son+1):
#         a = int(input(f"{i}. soni kiriting: "))
#         sonlars.append(a)
#     print(sum(sonlars))

# sonlar()

# 9

# def eng_katta(sonlar):
#     return max(sonlar)

# print(eng_katta([10, 8, 25, -5]))
        
# 10

# def eng_katta(sonlar):
#     return min(sonlar)

# print(eng_katta([10, 8, 25, -5]))

# 11

# def harflar(matn):
#     return len(matn).split()
# print(harflar("salom men python man"))

# 12
# def harflar(matn):
#     return len(matn)
# print(harflar("gfsagfdfkgr"))

# 13
# def eng_uzun_soz(matn):
#     return max(matn.split(), key=len)
# matn = "Men Python dasturlashni juda yaxshi ko'raman"
# print(eng_uzun_soz(matn))  # dasturlashni

# 14
# def teskari_sozlar(matn):    
#     sozlar = matn.split()
#     sozlar_tek = sozlar[::-1]
#     natija = ' '.join(sozlar_tek)
#     return natija
# matn = "Men Python dasturlashni yaxshi ko'raman"
# teskari = teskari_sozlar(matn)
# print(teskari)

# 15
# def ortacha(sonlar):
#     if len(sonlar) == 0:  # agar ro'yxat bo'sh bo'lsa
#         return 0
#     return sum(sonlar) / len(sonlar)

# sonlar = [4, 7, 10, 3]
# natija = ortacha(sonlar)
# print(natija)

