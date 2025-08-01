# Você está criando um programa em Python para simular um jogo simples
#  de adivinhação. O programa deve ter um número fixo, por exemplo, 7, 
# que o jogador deve adivinhar. O jogador terá até 3 tentativas para 
# acertar o número.
# Implemente o jogo utilizando um loop while para permitir que o
#  jogador faça múltiplas tentativas até acertar ou 
#  atingir o limite de tentativas. Utilize a estrutura else 
#  para exibir uma mensagem de encorajamento caso o jogador 
#  acerte e uma mensagem de consolo caso
#  as 3 tentativas se esgotem sem sucesso.

numero = 6
tentativa_total = 3
tentativas = 0
while tentativas < tentativa_total:
    numero_secreto = int (input("Digite o número secreto: "))
    tentativas +=1
   
    if numero_secreto == numero:
        print (" Parabéns você acertou!!")
        break
    else:
        print("Poxa não foi dessa vez, não desista, tente na proxima rodada")