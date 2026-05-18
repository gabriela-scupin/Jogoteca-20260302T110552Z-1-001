import os
import time
import random
import winsound
def jogar_genius():
#dicionários de cores
    dicionario_cores = {"VERDE": "20",
                        "AZUL":"90",
                        "LILAS":"D0",
                        "AMARELO":"6E",
                        "VERMELHO":"45"}
    dicionario_abreviacao  = {"V": "VERDE",
                            "A": "AZUL",
                            "M":"VERMELHO",
                            "L": "LILAS"}
    dicinario_sons = {"VERDE": 261,
                      "AZUL": 294,
                      "VERMELHO":329,
                      "LILAS": 349,}
    lista_sequencia = []



    def limpar_tela():
        os.system("color 0f")
        os.system("cls")

    limpar_tela()

    def mudar_cor(cor):
        codigo_cor = dicionario_cores[cor]
        os.system(f"color {codigo_cor} ")
        time.sleep(1)
        limpar_tela()


    print("""                                                                                                                                                                    
    ▄▄▄▄▄▄▄    ▄▄▄▄▄▄▄ ▄▄▄      ▄▄▄       ▄▄▄▄  ▄▄▄▄ ▄▄▄▄▄ ▄▄▄    ▄▄▄ ▄▄▄▄▄▄     ▄▄▄▄▄       ▄▄▄▄     ▄▄▄▄▄      ▄▄▄▄▄▄▄   ▄▄▄▄▄▄▄ ▄▄▄    ▄▄▄ ▄▄▄▄▄ ▄▄▄  ▄▄▄  ▄▄▄▄▄▄▄ 
    ███▀▀███▄ ███▀▀▀▀▀ ████▄  ▄████       ▀███  ███▀  ███  ████▄  ███ ███▀▀██▄ ▄███████▄   ▄██▀▀██▄ ▄███████▄   ███▀▀▀▀▀  ███▀▀▀▀▀ ████▄  ███  ███  ███  ███ █████▀▀▀ 
    ███▄▄███▀ ███▄▄    ███▀████▀███        ███  ███   ███  ███▀██▄███ ███  ███ ███   ███   ███  ███ ███   ███   ███       ███▄▄    ███▀██▄███  ███  ███  ███  ▀████▄  
    ███  ███▄ ███      ███  ▀▀  ███ ▀▀▀▀▀  ███▄▄███   ███  ███  ▀████ ███  ███ ███▄▄▄███   ███▀▀███ ███▄▄▄███   ███  ███▀ ███      ███  ▀████  ███  ███▄▄███    ▀████ 
    ████████▀ ▀███████ ███      ███         ▀████▀   ▄███▄ ███    ███ ██████▀   ▀█████▀    ███  ███  ▀█████▀    ▀██████▀  ▀███████ ███    ███ ▄███▄ ▀██████▀ ███████▀ 
                                                                                                                                                                        
                                                                                                                                                                        """)
    print("Irei mostrar uma sequencia de cores, e você deve repitir")

    input("aperte ENTER quando estiver pronto...")

    #LISTA DAS CORES
    lista_cores = ["VERDE", "AZUL", "VERMELHO", "LILAS"]

    #escolho uma cor aleatória
    while True:
        cor_aleatoria = random.choice(lista_cores)
    #insuro a cor na lista de sequencia
        lista_sequencia.append(cor_aleatoria)
    #vou percorrer a minha lista e usando o mudar_cor para exibir as cores
        for cor in lista_sequencia:
            mudar_cor(cor)
            print(""" 
                V - VERDE
                A- AZUL
                M - VERMELHO
                L - LILAS 
                """)
            input("Digite a sequencia de cores: ")
            frequencia_som = dicinario_sons[cor]
            os.system(f"color {mudar_cor}")
            winsound.Beep(frequencia_som,1000)
            time.sleep(1)
            limpar_tela()
            lista_resposta = []

        for letra in lista_resposta:
            cor = dicionario_abreviacao[letra]
            lista_resposta.append(cor)
        if lista_sequencia != lista_resposta:
            print("Você perdeu!!!")
            print ("A sequencia era:")
            print (*lista_sequencia)
            break
        else: 
            print ("Você acertou")
            print("vamos para a próxima fase.")
            input("Aperte ENTER para continuar...")
