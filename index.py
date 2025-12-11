print("Bem-vindo, Herói!")

nome = input("Digite o nome do seu herói: ")

while True:
    xp_atual = input("Digite a quantidade de XP atual do seu herói: ").strip()
    if xp_atual.isdigit():
        xp_atual = int(xp_atual)
        break
    else:
        print("Por favor, insira um número válido para o XP.")

def nivel(xp_atual):
    if xp_atual <= 1000:
        return "Ferro ⚫"
    elif xp_atual > 1000 and xp_atual <= 2000:
        return "Bronze 🟤"
    elif xp_atual > 2000 and xp_atual <= 5000:
        return "Prata ⚪"
    elif xp_atual > 5000 and xp_atual <= 7000:
        return "Ouro 🟡"
    elif xp_atual > 7000 and xp_atual <= 8000:
        return "Platina 🟢"
    elif xp_atual > 8000 and xp_atual <= 9000:
        return "Ascendente 🔷"
    elif xp_atual > 9000 and xp_atual <= 10000:
        return "Imortal 🔺"
    elif xp_atual > 10000:
        return "Radiante 🔶"

print(f"Herói {nome} está atualmente no nível {nivel(xp_atual)} com {xp_atual} XP.")

mais_xp = input("Você ganhou mais XP? (S/N): ")

while mais_xp.lower() in ["s", "sim", "ss"]:

    while True:
        xp_ganho = input("Quanto de XP você ganhou? ").strip()

        if xp_ganho.isdigit():
            xp_ganho = int(xp_ganho)
            break
        
        else:
            print("Por favor, insira um número válido para o XP ganho.")

    xp_atual += xp_ganho
    
    print(f"Parabéns, {nome}! Seu novo total de XP é {xp_atual}.")
    print(f"Você está no nível {nivel(xp_atual)}!")
 
    mais_xp = input("Você ganhou mais XP? (S/N): ")

print(f"Continue se dedicando, {nome}! Nos vemos nos próximos desafios.")