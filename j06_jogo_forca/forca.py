import os
import random

def limpar():
    """Função para limpar a tela do prompt"""
    os.system("cls")

def escolher_palavra() -> str: 
    """Função para escolher e retornar a palavra aleatória"""
    palavras = ["Oi", "Casa", "Morango", "Circo", "Godofredo"]

    palavra_aleeatoria = random.choice(palavras)

    #retorna a palavra para quem chamou a função
    return palavra_aleeatoria

    palavra_escolhida = escolher_palavra()

    print(palavra_escolhida)

def desenhar_forca(erro:int):
    """Imprime o desenho da forca ependendo da quantidade de erros"""
    limpar()
    
    
    if erro == 0:
        print("""
                    --------
                    |
                    |
                    |
                    """)
    if erro == 1:
        print(r"""
                    --------
                    |    (- -)
                    |      
                    |      
                    """)
    elif erro == 2:
        print(r"""
                    --------
                    |    (- -)
                    |      |
                    |      
                    """)
    elif erro == 3:
        print(r"""
                    --------
                    |    (- -)
                    |      |
                    |     /
                    """)
    elif erro == 4:
        print(r"""
                    --------
                    |    (- -)
                    |      |
                    |     / \
                    """)
    elif erro == 5:
        print(r"""
                    --------
                    |    (- -)
                    |     -|
                    |     / \
                    """)
    elif erro == 6:
        print(r"""
                    --------
                    |    (- -)
                    |     -|-
                    |     / \
                    """)
    elif erro == 7:
        print(r"""
                    --------
                    |    (x x)
                    |     -|-
                    |     / \
                    """)

def gerar_tracos(palavra:str)->list:
    """Gera e retorna uma lista contendo underlines na mesma quantidade que as letras da palavra"""
    quantidade_de_letras = len(palavra)
    tracos = []

    contador = 0
    while contador < quantidade_de_letras:
        tracos.append("_")
        contador = contador + 1

    return tracos
    

lista_tracos = gerar_tracos("Casa")
print(*lista_tracos)

def perguntar_letra():
    letra = (input("Qual letra você quer chutar?")).lower()
    while len(letra) != 1:
            letra  = input("Eu disse UMA letra")
    return letra

def jogar_forca():
    #tela inicial do jogo

    print(r"""
  _____   U  ___ u   ____       ____     _      
 |" ___|   \/"_ \/U |  _"\ u U /"___|U  /"\  u  
U| |_  u   | | | | \| |_) |/ \| | u   \/ _ \/   
\|  _|/.-,_| |_| |  |  _ <    | |/__  / ___ \   
 |_|    \_)-\___/   |_| \_\    \____|/_/   \_\  
 )(\\,-      \\     //   \\_  _// \\  \\    >>  
(__)(_/     (__)   (__)  (__)(__)(__)(__)  (__) 
          
          
┌─┐┬─┐┌─┐┌─┐┌─┐┬┌─┐┌┐┌┌─┐  ┌─┐┌┐┌┌┬┐┌─┐┬─┐  ┌─┐┌─┐┬─┐┌─┐  ┬┌┐┌┬┌─┐┬┌─┐┬─┐
├─┘├┬┘├┤ └─┐└─┐││ ││││├┤   ├┤ │││ │ ├┤ ├┬┘  ├─┘├─┤├┬┘├─┤  ││││││  │├─┤├┬┘
┴  ┴└─└─┘└─┘└─┘┴└─┘┘└┘└─┘  └─┘┘└┘ ┴ └─┘┴└─  ┴  ┴ ┴┴└─┴ ┴  ┴┘└┘┴└─┘┴┴ ┴┴└─""")
