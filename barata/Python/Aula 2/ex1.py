n1=float(input("Nota 1 de 0 a 10"))
n2=float(input("Nota 2 de 0 a 10"))
n3=((n1+n2)/2)

a1=int(input("digite o numero de aulas dadas"))
a2=int(input("digite o numero de aulas assistidas"))
a3=((a2/a1)*100)

if a3<=75:
    print("Reprovado independente da nota")
elif a3>75 != n3>=7:
    print("aprovado")
elif a3>75 != n3>=5:
    print("Recuperação")
elif a3>75 != n2<5:
    print("Reprovado por nota")