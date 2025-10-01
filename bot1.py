# Mini Bot de Perguntas sobre Tênis

print("🤖: Olá! Eu sou o TeBot, seu assistente de Tênis.")
print("Digite 'sair' para encerrar a conversa.\n")

while True:
    pergunta = input("Você: ").strip().lower()

    if pergunta == "sair":
        print("TeBot: Até mais!👋")
        break

    # Respostas pré-definidas
    elif "jogar" in pergunta or "joga" in pergunta:
        print("🤖: Dois jogadores lançam uma bola, usando uma raquete,acima da rede que separa uma quadra")

    elif "objetivo" in pergunta:
        print("🤖: O jogador deve rebater a bola com a raquete para o lado do adversário para atingir mais pontos. O esporte exige raciocínio rápido e estrátegia dos competidores")

    elif "origem" in pergunta or "surgiu" in pergunta:
        print("🤖: O Tênis surgiu na França no século XII,com o Jeu de Paume traduzido que pode ser traduzido para jogo de palma de mão. A atividade consistia em rebater uma bola com a mão contra um muro")

    elif "equipamento" in pergunta:
        print("🤖: Raquete de Tênis, Bola de Tênis, Uniforme do Tênis, Acessórios do Tênis")

    elif "regras" in pergunta:
        print("🤖: A bola de tênis deve cumprir uma série de especificações, em termos de peso, tamanho e cor, O servidor é o jogador que coloca a bola em jogo. O recebedor é o jogador que está pronto para devolver a bola sacada pelo servidor, A quadra de tênis tem 23,77 metros de comprimento e 8,23 metros de largura nos jogos individuais; e 10,97 metros de largura nos jogos de duplas")
      
    elif "uniforme" in pergunta:
    print("🤖: O uniforme do tênis, quando este começou a popularizar-se, era camisa polo e bermuda branca para os homens e camiseta polo e saia branca para as mulheres")

    else:
    print("🤖: Hmmm... não entendi. Pergunte sobre jogar, objetivo, origem, equipamento, regras ou uniforme.")
