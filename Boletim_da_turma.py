#Criação da lista de alunos
alunos = []

#Função para cadastrar alunos
def cadastrar_aluno():
    numero_de_provas = int(input("\nDigite o número de provas dos alunos: "))
    if numero_de_provas <= 0:
        print("\nNúmero de provas inválido. O número de provas deve ser maior que zero.")
        return cadastrar_aluno()
    while True:
        nome = input("\nDigite o nome do aluno: (Ou digite 0 para sair) ")
        if nome == "0":
            print("Cadastro encerrado.")
            break
        notas = []
        for i in range(numero_de_provas):
            nota = float(input(f"Digite a nota da prova {i+1} do aluno {nome}: "))
            if nota < 0 or nota > 10:
                print("\nNota inválida. Digite uma nota entre 0 e 10.")
                nota = float(input(f"Digite a nota {i+1} do aluno {nome}: "))
            notas.append(nota)
        alunos.append([nome, notas])

#Função para calcular a média e situação dos alunos
def calcular_media_e_situacao():
    for aluno in alunos:
        nome = aluno[0]
        notas = aluno[1]
        media = sum(notas) / len(notas) # sum(notas) soma todas as notas e len(notas) retorna o número de notas
        if media >= 7:
            situacao = "Aprovado(a)"
            print(f"\nAluno: {nome} - Média: {media:.2f} - Situação: {situacao}")
        elif media >= 5:
            situacao = "Recuperação"
            print(f"\nAluno: {nome} - Média: {media:.2f} - Situação: {situacao}")
        else:
            situacao = "Reprovado(a)"
            print(f"\nAluno: {nome} - Média: {media:.2f} - Situação: {situacao}")
        aluno.append(media)
        aluno.append(situacao)

#Função para mostrar o ranking dos alunos
def mostrar_ranking():
    alunos_ordenados = sorted(alunos, key=lambda x: x[2], reverse=True) #Ordena a lista de alunos, o parâmetro key=lambda x: x[2] indica que a ordenação será feita 
    print("\n" + "=" * 45)                                              #com base na média (índice 2 da lista de cada aluno), e reverse=True indica que a ordenação será decrescente
    print(f"{'RANKING DOS ALUNOS':^45}")
    print("=" * 45)
    print(f"{'Pos':<5}{'Nome':<18}{'Média':>7}   {'Situação':<11}")
    print("-" * 45)      

    for i, aluno in enumerate(alunos_ordenados, start=1):   #enumerate() é uma função que retorna um objeto enumerado, que é uma sequência de tuplas contendo o índice
        nome = aluno[0]                                     #e o valor correspondente da lista. O parâmetro start=1 indica que a contagem dos índices deve começar em 1, em vez do padrão 0
        media = aluno[2]
        situacao = aluno[3]
        print(f"{i:<5}{nome:<18}{media:>7.2f}   {situacao:<11}")

    print("-" * 45)

#guardar presença de 5 dias em uma lista
def registrar_presenca():
    for aluno in alunos:
        print(f"\nPresença de {aluno[0]}:")
        presencas = []

        for dia in range(5):    #Loop para registrar a presença de 5 dias
            presente = input(f"Dia {dia + 1} digite P para presente ou F para faltou: ").strip().upper()
            if presente not in ['P', 'F']:
                print("Entrada inválida. Digite P para presente ou F para faltou.")
                presente = input(f"Dia {dia + 1} digite P para presente ou F para faltou: ").strip().upper()
            presencas.append(presente == 'P')   #Adiciona True se o aluno estiver presente e False se estiver ausente

        aluno.append(presencas)

        print(f"\nPresenças de {aluno[0]}: {sum(presencas)} de 5")
        for dia, veio in enumerate(presencas, start=1):
            print(f"Dia {dia}: {'Presente' if veio else 'Faltou'}")


cadastrar_aluno()

calcular_media_e_situacao()

mostrar_ranking()

registrar_presenca()