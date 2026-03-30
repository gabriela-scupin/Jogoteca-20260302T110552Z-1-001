import random
#fazendo jogo de pedra papel tesoura

print("""
⠀⢀⠤⠤⢄⡀⠀⠀⠀⠀⠀⠀⣠⠤⠒⠒⢤⠀
⠀⣏⠀⠀⠀⠈⠳⡄⠀⠀⡰⠚⠁⠀⠀⠀⢘⡄
⢸⠁⠀⠀⠤⣤⣤⡎⠉⠉⣱⣤⣴⡄⠀⠀⠀⡇
⠘⡄⠀⠀⠀⠀⢈⣷⠤⠴⢺⣀⠀⠀⠀⠀⢀⡇
⠀⠡⣀⣀⣤⠶⠻⡏⠀⠀⢸⡟⠙⣶⡤⠤⠼⠀
⠀⠀⢠⡾⠉⠀⢠⡇⠀⠀⢸⠃⠀⠈⣿⣆⠀⠀
⠀⠀⣿⣠⢶⣄⠀⡇⠀⠀⠘⣇⣀⡤⢌⣙⡲⠀
⠀⠀⠀⠀⠀⠙⠼⠁⠀⠀⠀⠿⠋⠀⠀⠀⠀⠀⠀
       MAE
      FILHO
     CHINELO """)

escolha_jogador = input("ESCOLHA UM DOS TRES ACIMA: ").upper()

escolha_computador = random.choice(["MAE", "FILHO", "CHINELO"])

print(f"EU ESCOLHI {escolha_computador}")

if escolha_jogador == escolha_computador:
    print(f"EMPATE!")

elif escolha_jogador == "MAE" and escolha_computador == "FILHO":
    print(f"A MAE GANHA DO FILHO! VOCÊ GANHOU!!!!")
elif escolha_jogador == "FILHO" and escolha_computador == "MAE":
    print(f"A MAE GANHA DO FILHO! VOCÊ PERDEU!!!!")
elif escolha_jogador == "FILHO" and escolha_computador == "CHINELO":
    print(f"O FILHO ESCONDE O CHINELO! VOCE GANHOU!!!!")
elif escolha_jogador == "CHINELO" and escolha_computador == "FILHO":
    print(f"O FILHO ESCONDE O CHINELO! VOCÊ PERDEU!!!!")
elif escolha_jogador == "CHINELO" and escolha_computador == "MAE":
    print(f"O CHINELO MATA A MAE! VOCÊ GANHOU!!!!")
elif escolha_jogador == "MAE" and escolha_computador == "CHINELO":
    print(f"O CHINELO MATA A MAE! VOCÊ PERDEU!!!!")