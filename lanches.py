print("=== Lá no Polivalente ===")
(" " * 4, "Lanchonete")

nome_cliente = input("Por Favor, Digite o seu Nome: ")
print(f"Olá, {nome_cliente}")

print("=== NOSSO CARDÁPIO ===")
print("1. Hambúrguer Top - R$ 39,90")
print("2. Fritas - R$ 19,90")
print("3. Refrigerante - R$ 09,90")
print("2. Hot-Dog - R$ 29,90")

print("\n Faça o seu pedido")
qtd_hambúrguer = int(input("Quantos hamburgueres você deseja? "))
qtd_fritas = int(input("Quantas fritas você deseja? "))
qtd_refrigerante = int(input("Quantos refrigerantes você deseja? "))
qtd_hotdog = int(input("Quantos hot-dog você deseja? "))

total_hambúrguer = qtd_hambúrguer * 39,90
total_fritas = qtd_fritas * 19,90
total_refrigerante = qtd_refrigerante * 9,90
total_hotdog = qtd_hotdog * 29,90
valor_total = total_hambúrguer + total_fritas + total_refrigerante + total_hotdog

print("\n" + "=" * 30)
print(" " * 8 + "CUPOM FISCAL" + " " * 8)
print("=" * 30)
print(f"Cliente: {nome_cliente}")
print(f"Total Hambúrguer Top: {total_hambúrguer}")
print(f"Total Fritas: {total_fritas}")
print(f"Total refrigerantes: {total_refrigerantes}")
print(f"Total Hot-Dog: {total_hotdog}")

print(f"Total do pedido: {valor_total}")

