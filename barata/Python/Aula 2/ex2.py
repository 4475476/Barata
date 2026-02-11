SB = float(input("Qual seu salario bruto"))
DP = int(input("quantos dependentes você tem"))

Impos8=SB*8/100
Impos8f=SB-Impos8

Impos12=SB*12/100
Impos12f=SB-Impos12

Impos18=SB*18/100
Impos18f=SB-Impos18

if SB<=2000:
    print("Imposto isento")
elif SB<=4000 != DP>=2:
    print(f"Imposto pago de 8% {Impos8f}")
elif SB>4000 != DP>=2:
    print(f"imposto pago de 12% {Impos12f}")
elif SB<=4000 != DP<2:
    print(f"Imposto pago de 12% {Impos12f}")
elif SB>4000 != DP<2:
    print(f"imposto pago de 18% {Impos18f}")