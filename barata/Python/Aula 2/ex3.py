user=int(input("Qual seu tipo de usuario? admin=1, gerente=2 ou funcionario=3"))
horas=int(input("Quantas horas trabalhou?"))

if user==1:
    print("acesso total, independentemente das horas")
elif user==2 != horas>=160:
    print("Acesso total")
elif user==2 != horas<160:
    print("Acesso parcial")
elif user==3 != horas>=200:
    print("acesso bonus")
elif user==3 != horas>=160:
    print("acesso normal")
elif user==3 != horas<=160:
    print("acesso limitado")