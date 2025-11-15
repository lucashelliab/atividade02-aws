print("=== CALCULADORA DE CONSUMO DE COMBUSTÍVEL ===")

# Entrada dos dados
distancia = float(input("Digite a distância percorrida (km): "))
combustivel = float(input("Digite o total de combustível gasto (litros): "))

# Cálculo do consumo médio
consumo_medio = distancia / combustivel

# Exibição dos resultados
print("\n--- RESULTADO ---")
print(f"Distância percorrida: {distancia} km")
print(f"Combustível gasto: {combustivel} L")
print(f"Consumo médio: {consumo_medio:.2f} km/L")
