import time
import os

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

# Todos os produtos com 20% de desconto
produtos = {
    "1": {"nome": "Camisa", "preco": 70.00, "desconto": 20},
    "2": {"nome": "Bermuda", "preco": 90.00, "desconto": 20},
    "3": {"nome": "Chinelo", "preco": 50.00, "desconto": 20},  # SEU VALOR FIXO
    "4": {"nome": "Calça", "preco": 120.00, "desconto": 20},
    "5": {"nome": "Boné", "preco": 40.00, "desconto": 20}
}

limpar()
print("=" * 55)
print("           🛒 SISTEMA DE CAIXA – LEITOR DE CÓDIGOS 🛒")
print("=" * 55)

print("\nDigite o código do produto:")
print("1 - Camisa")
print("2 - Bermuda")
print("3 - Chinelo")
print("4 - Calça")
print("5 - Boné\n")

codigo = input("📟 Passe o código do produto: ")

print("\n📡 Lendo código...\n")
time.sleep(1)
print("🔊 BIP!")
time.sleep(0.5)

# Validação do código
if codigo in produtos:
    item = produtos[codigo]
else:
    limpar()
    print("❌ Código inválido! Reinicie o programa.")
    exit()

produto = item["nome"]
preco = item["preco"]
desconto = item["desconto"]

limpar()
print("=" * 55)
print("                 🛍️ PRODUTO IDENTIFICADO 🛍️")
print("=" * 55)

print(f"📦 Produto: {produto}")
print(f"💲 Preço: R$ {preco:.2f}")
print(f"🏷️  Desconto disponível: {desconto}%")
print(f"🧾 Código lido: {codigo}")
print("-" * 55)

opcao = input("\nAplicar o desconto? (sim/não): ").strip().lower()

print("\n⏳ Processando...\n")
time.sleep(1)

limpar()
print("=" * 55)
print("                  📊 RESULTADO DA VENDA 📊")
print("=" * 55)

if opcao == "sim":
    valor_desconto = preco * (desconto / 100)
    preco_final = preco - valor_desconto

    print(f"✔️ Desconto aplicado no produto: {produto}")
    print(f"💸 Valor do desconto: R$ {valor_desconto:.2f}")
    print(f"💰 Preço final a pagar: R$ {preco_final:.2f}")

elif opcao == "não" or opcao == "nao":
    print("⚠️ Sem desconto aplicado.")
    print(f"💰 Preço final: R$ {preco:.2f}")

else:
    print("❌ Opção inválida! Digite apenas SIM ou NÃO.")

print("\n" + "=" * 55)
print("Obrigado por usar o sistema! Volte sempre! 😊")
print("=" * 55)
