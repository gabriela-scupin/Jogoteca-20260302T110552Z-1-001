import random
def jogar_calculadora():
      print(r"""
      ____     ____     _____         ____   __    __   _____         ____     ______       ____     ______       ____    
      / ___)   (    )   (_   _)       / ___)  ) )  ( (  (_   _)       (    )   (_  __ \     / __ \   (   __ \     (    )   
      / /       / /\ \     | |        / /     ( (    ) )   | |         / /\ \     ) ) \ \   / /  \ \   ) (__) )    / /\ \   
      ( (       ( (__) )    | |       ( (       ) )  ( (    | |        ( (__) )   ( (   ) ) ( ()  () ) (    __/    ( (__) )  
      ( (        )    (     | |   __  ( (      ( (    ) )   | |   __    )    (     ) )  ) ) ( ()  () )  ) \ \  _    )    (   
      \ \___   /  /\  \  __| |___) )  \ \___   ) \__/ (  __| |___) )  /  /\  \   / /__/ /   \ \__/ /  ( ( \ \_))  /  /\  \  
      \____) /__(  )__\ \________/    \____)  \______/  \________/  /__(  )__\ (______/     \____/    )_) \__/  /__(  )__\ 
                                                                                                                        
                                                                                                                                                                                                                              
                                                      bem vindo(a)!                                           """)

      print("""
      *********************************     
      *   1-Noob (de 1 á 10)          *
      *   2-médio( de 1 á 20)         *
      *   3- profissional (de 1 á 50) *
      *   4-SENAI (de 1 á 200)        *
      *********************************          
            """)

      ################################################## 
      nivel= int(input ("escolha o nivel"))
      if nivel == 1:


            numero_aleatorio = random.randint(1,10)


            numero= int(input("qual sera o numero?"))

      if numero== numero_aleatorio:
            print("parabens vc acertou!")
      else:
            print("voce errou, tenta a sorte!")
            print(numero_aleatorio)

      #################################################

      nivel= int(input ("escolha o nivel"))
      if nivel == 2:
      

            numero_aleatorio = random.randint(1,10)


      numero= int(input("qual sera o numero?"))

      if numero== numero_aleatorio:
            print("parabens vc acertou!")
      else:
            print("voce errou, tenta a sorte!")
            print(numero_aleatorio)

      ######################################################


      nivel= int(input ("escolha o nivel"))
      if nivel == 3:
      

            numero_aleatorio = random.randint(1,10)


            numero= int(input("qual sera o numero?"))

      if numero== numero_aleatorio:
            print("parabens vc acertou!")
      else:
            print("voce errou, tenta a sorte!")
            print(numero_aleatorio)
      ###################################################

      nivel= int(input ("escolha o nivel"))
      if nivel == 4:
   

            numero_aleatorio = random.randint(1,10)


            numero= int(input("qual sera o numero?"))

      if numero== numero_aleatorio:
            print("parabens vc acertou!")
      else:
            print("voce errou, tenta a sorte!")
            print(numero_aleatorio)
