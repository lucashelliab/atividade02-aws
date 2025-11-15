import time

valor = float(input("Digite o valor em reais: R$ "))

print("\nConvertendo...")
time.sleep(0.8)

taxa_dolar = 5.20
taxa_euro = 6.15

dolar = valor / taxa_dolar
euro = valor / taxa_euro

print(f"\n💵 Dólares: US$ {dolar:.2f}")
print(f"💶 Euros:   € {euro:.2f}")
3,