print("=== CALCULADORA DE MÉDIA ESCOLAR ===")

# Entrada das notas
nota1 = float(input("Digite a Nota 1: "))
nota2 = float(input("Digite a Nota 2: "))
nota3 = float(input("Digite a Nota 3: "))

# Cálculo da média
media = (nota1 + nota2 + nota3) / 3

# Exibição dos resultados
print("\n--- RESULTADO ---")
print(f"Nota 1: {nota1}")
print(f"Nota 2: {nota2}")
print(f"Nota 3: {nota3}")
print(f"Média final: {media:.2f}")
