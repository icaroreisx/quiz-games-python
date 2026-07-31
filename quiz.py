from time import sleep
contador = 0
print("Seja muito bem vindo ao Quiz de gamers")
answer_user = input("Quer começar? (S/N) ").upper()

if answer_user != "S":
    quit()
print('Boa sorte!')
sleep(1)
print("Carregando perguntas...")
sleep(3)
print("-" * 75)
print("Quem desenvolveu o jogo Grand Traft Auto (GTA)?\n (A) Rockstar Games \n (B) Ubisoft \n (C) Activision \n (D) EA \n")
print("-" * 75)
answer_1 = input('Resposta: ').upper()
print('Verificando...')
sleep(2)
if answer_1 == "A":
    print("\033[32mCorreto!\033[m")
    contador += 1
else: 
    print("\033[31mIncorreto!\033[m")

sleep(1)
print("-" * 75)
print("Qual é o nome do protagonista do jogo GTA San Andreas?\n (A) Carlos John \n (B) Carl Johnson \n (C) Carl Jaqueline \n (D) Carlos johnson ")
print("-" * 75)
answer_2 = input('Resposta: ').upper()
print('Verificando...')
sleep(2)
if answer_2 == "B":
    print("\033[32mCorreto!\033[m")
    contador += 1

else: 
    print("\033[31mIncorreto!\033[m")

sleep(1)
print("-" * 75)
print("Qual é a cidade onde o jogo GTA San Andreas começa?\n (A) Vice City\n (B) Liberty City\n (C) Los Santos\n (D) Las Venturas")
print("-" * 75)
answer_3 = input('Resposta: ').upper()
print('Verificando...')
sleep(2)
if answer_3 == "C":
    print("\033[32mCorreto!\033[m")
    contador += 1

else: 
    print("\033[31mIncorreto!\033[m")

sleep(1)
print("-" * 75)
print("Em Minecraft, qual minério é usado para fabricar uma mesa de encantamentos?\n (A) Ferro\n (B) Ouro\n (C) Diamante\n (D) Redstone")
print("-" * 75)
answer_4 = input('Resposta: ').upper()
print("Verificando...")
sleep(2)
if answer_4 == "C":
    print("\033[32mCorreto!\033[m")
    contador += 1
else: 
    print("\033[31mIncorreto!\033[m")

sleep(1)
print("-" * 75)
print("Qual é o nome do encanador da Nintendo?\n (A) Luigi\n (B) Mario\n (C) Sonic\n (D) Yoshi")
print("-" * 75)
answer_5 = input('Resposta: ').upper()
print("Verificando...")
sleep(2)
if answer_5 == "B":
    print("\033[32mCorreto!\033[m")
    contador += 1
else: 
    print("\033[31mIncorreto!\033[m")

sleep(1)
print("-" * 75)
print('Qual destes personagens é o mascote da Sega?\n (A) Mario\n (B) Sonic\n (C) Crash\n (D) Kirby')
print("-" * 75)
answer_6 = input('Resposta: ').upper()
print("Verificando...")
sleep(2)
if answer_6 == 'B':
    print("\033[32mCorreto!\033[m")
    contador += 1
else:
    print("\033[31mIncorreto!\033[m")

sleep(1)
print("-" * 75)
print('Qual destes jogos é um battle royale?\n (A) GTA V\n (B) Fortnite\n (C) FIFA\n (D) Minecraft ')
print("-" * 75)

answer_7 = input('Resposta: ').upper()
print('Verificando...')
sleep(2)
if answer_7 == 'B':
    print("\033[32mCorreto!\033[m")
    contador += 1
else: 
    print("\033[31mIncorreto!\033[m")

print('Calculando pontuação...')
sleep(3)

print(f"Sua pontuação foi de {contador}/7")


if contador == 7:
    print('\033[32mPARABÉNS!!! pontuação máxima\033[m')
elif contador >= 5:
    print("Muito bom!")
elif contador >= 3:
    print("Bom, mas dá para melhorar.")
else:
    print("Continue treinando!")
