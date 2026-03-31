import random

#fazendo jogo de par ou impar

print(""" _  (`-') (`-')  _    (`-')                                 _     <-. (`-')   _  (`-') (`-')  _    (`-')  
 \-.(OO ) (OO ).-/ <-.(OO )          .->        .->        (_)       \(OO )_  \-.(OO ) (OO ).-/ <-.(OO )  
 _.'    \ / ,---.  ,------,)    (`-')----. ,--.(,--.       ,-(`-'),--./  ,-.) _.'    \ / ,---.  ,------,) 
(_...--'' | \ /`.\ |   /`. '    ( OO).-.  '|  | |(`-')     | ( OO)|   `.'   |(_...--'' | \ /`.\ |   /`. ' 
|  |_.' | '-'|_.' ||  |_.' |    ( _) | |  ||  | |(OO )     |  |  )|  |'.'|  ||  |_.' | '-'|_.' ||  |_.' | 
|  .___.'(|  .-.  ||  .   .'     \|  |)|  ||  | | |  \    (|  |_/ |  |   |  ||  .___.'(|  .-.  ||  .   .' 
|  |      |  | |  ||  |\  \       '  '-'  '\  '-'(_ .'     |  |'->|  |   |  ||  |      |  | |  ||  |\  \  
`--'      `--' `--'`--' '--'       `-----'  `-----'        `--'   `--'   `--'`--'      `--' `--'`--' '--' """)

variavel= input("Você é par ou impar?").upper()

numero= int(input("Agora escolha um nímero de 1 a 10: "))
if numero > 10:
    print(f"Você não tem mais que 10 dedos!")
    exit()

numero2 = random.randint(1,10)

print(f"Eu escolhi {numero2}")

resultado1= (numero + numero2) % 2

if resultado1 == 0 and variavel == "PAR":
    print(f"PAR! Voce ganhouuuuuuuu")
elif resultado1 == 0 and variavel == "IMPAR":
    print(f"PAR! Voce perdeu hahhahha")
elif variavel == "IMPAR" and resultado1 != 0:
    print(f"IMPAR! PARABENSSSS")
elif variavel == "PAR" and resultado1 !=0:
    print(f"IMPAR! Voce perdeu!!!!!!")


