ValVe = float(input("qual o valor do veiculo? "))
ValEnt = float(input("Qual o valor de entrada? "))
Qp = int(input("Qual a quantidade de parcelas? "))

VF = ValVe-ValEnt


if ValEnt<=(ValVe*20/100):
    print(f"valor financiado é {VF}")
    print(f"O percentual de juros aplicado é nulo")
    print(f"O valor final é nenhum")
    print("Financiamento negado")
elif Qp<=24:
    juros = ValEnt*0.012*Qp
    Mont = ValEnt+juros
    parcela = Mont/Qp
    print(f"valor financiado é {VF}")
    print(f"O percentual de juros aplicado é {1.2} no mês")
    print(f"O valor final é {Mont}")
    print(f"O valor da parcela é {parcela:.2f}")
elif Qp<=48:
    juros = ValEnt*0.015*Qp
    Mont = ValEnt+juros
    parcela = Mont/Qp
    print(f"valor financiado é {VF}")
    print(f"O percentual de juros aplicado é {1.5} no mês")
    print(f"O valor final é {Mont}")
    print(f"O valor da parcela é {parcela:.2f}")
else:
    juros = ValEnt*0.02*Qp
    Mont = ValEnt+juros
    parcela = Mont/Qp
    print(f"valor financiado é {VF}")
    print(f"O percentual de juros aplicado é {2} no mês")
    print(f"O valor final é {Mont}")
    print(f"O valor da parcela é {parcela:.2f}")
