# Grafo Ponderado em Lista de Arestas com o Algoritmo de Dijkstra.

vertices = []

grafo = []  # Cada aresta terá [origem, destino, peso]

direcionado = False


def CriarGrafo():
    global direcionado

    while True:
        tipo = input("O grafo é direcionado? (s/n): ").lower()

        if tipo == "s":
            direcionado = True
            return

        elif tipo == "n":
            direcionado = False
            return

        else:
            print("Opção inválida!")


def ExibirGrafo():
    if vertices:
        print("\n--- Lista de Arestas Ponderadas ---")
        print(f"Vértices: {vertices}")
        print("Arestas:")

        for aresta in grafo:
            print(f"{aresta[0]} -> {aresta[1]} | Peso: {aresta[2]:g}")

    else:
        print("O grafo está vazio.")


def InserirVertice(vertice):
    if vertice not in vertices:
        vertices.append(vertice)
        print(f"Vértice {vertice} adicionado!")

    else:
        print(f"O vértice {vertice} já existe no grafo.")

    ExibirGrafo()


def RemoverVertice(vertice):
    if vertice in vertices:

        for aresta in grafo[:]:
            if aresta[0] == vertice or aresta[1] == vertice:
                grafo.remove(aresta)

        vertices.remove(vertice)

        print(f"Vértice {vertice} removido!")
        ExibirGrafo()

    else:
        print(f"O vértice {vertice} não existe no grafo.")


def InserirAresta(vertice1, vertice2, peso):

    if vertice1 not in vertices:
        print("O vértice 1 não existe! Crie ele no menu!")
        return

    if vertice2 not in vertices:
        print("O vértice 2 não existe! Crie ele no menu!")
        return

    if peso < 0:
        print("O peso não pode ser negativo!")
        return

    for aresta in grafo:
        if aresta[0] == vertice1 and aresta[1] == vertice2:
            print("Essa aresta já existe no grafo!")
            return

    grafo.append([vertice1, vertice2, peso])

    if not direcionado and vertice1 != vertice2:
        grafo.append([vertice2, vertice1, peso])

    print("Aresta ponderada adicionada!")
    ExibirGrafo()


def RemoverAresta(vertice1, vertice2):

    if vertice1 in vertices and vertice2 in vertices:

        removidas = 0

        for aresta in grafo[:]:
            if aresta[0] == vertice1 and aresta[1] == vertice2:
                grafo.remove(aresta)
                removidas += 1

        if not direcionado:
            for aresta in grafo[:]:
                if aresta[0] == vertice2 and aresta[1] == vertice1:
                    grafo.remove(aresta)
                    removidas += 1

        if removidas:
            print("Aresta removida!")
            ExibirGrafo()

        else:
            print("Essa aresta não existe no grafo.")

    else:
        print("Um ou ambos os vértices não existem no grafo.")


def CalcularGrau():

    if vertices:

        for vertice in vertices:
            saida = 0
            entrada = 0

            for aresta in grafo:
                if aresta[0] == vertice:
                    saida += 1

                if aresta[1] == vertice:
                    entrada += 1

            if direcionado:
                print(
                    f"Vértice {vertice}:"
                    f"\n Grau de saída = {saida}"
                    f"\n Grau de entrada = {entrada}"
                    f"\n Grau Total = {entrada + saida}"
                )

            else:
                print(f"Grau do vértice {vertice}: {saida}")

    else:
        print("Não existe grafo.")


def ExisteAresta(vertice1, vertice2):

    existe = False

    for aresta in grafo:
        if aresta[0] == vertice1 and aresta[1] == vertice2:
            existe = True
            break

    if existe:
        print("Existe uma aresta entre os vértices!")

    else:
        print("Não existe uma aresta entre os vértices.")


def ListarVizinhos(vertice):

    if vertice not in vertices:
        print(f"O vértice {vertice} não existe no grafo.")
        return

    vizinhos = []

    for aresta in grafo:
        if aresta[0] == vertice:
            vizinhos.append((aresta[1], aresta[2]))

    if vizinhos:
        print(f"Vizinhos do vértice {vertice}:")

        for vizinho, peso in vizinhos:
            print(f"Vértice: {vizinho} | Peso: {peso:g}")

    else:
        print(f"O vértice {vertice} não possui vizinhos.")


def VerificarPercurso(vertice1, vertice2):

    if vertice1 not in vertices:
        print(f"O vértice {vertice1} não existe no grafo.")
        return

    if vertice2 not in vertices:
        print(f"O vértice {vertice2} não existe no grafo.")
        return

    visitados = []
    fila = [vertice1]

    while fila:

        atual = fila.pop(0)

        if atual == vertice2:
            print(f"Existe percurso de {vertice1} até {vertice2}!")
            return

        if atual not in visitados:
            visitados.append(atual)

            for aresta in grafo:
                if aresta[0] == atual and aresta[1] not in visitados and aresta[1] not in fila:
                    fila.append(aresta[1])

    print(f"Não existe percurso de {vertice1} até {vertice2}.")


# Algoritmo de Dijkstra

def AlgoritmoDijkstra(origem, destino):

    if origem not in vertices:
        print(f"O vértice {origem} não existe no grafo.")
        return

    if destino not in vertices:
        print(f"O vértice {destino} não existe no grafo.")
        return

    # Verificar se existem pesos negativos
    for aresta in grafo:
        if aresta[2] < 0:
            print("Não é possível executar Dijkstra com pesos negativos!")
            return


    processados = []     # Iniciar a lista de vértices processados
    
    distancia = {} # Criar o dicionário de distâncias
    anterior = {} # Criar o dicionário de vértices anteriores

    for vertice in vertices:
        distancia[vertice] = float("inf")
        anterior[vertice] = None

    distancia[origem] = 0

    # Enquanto existirem vértices não processados
    while len(processados) < len(vertices):

        # Selecionar o vértice não processado com a menor distância conhecida
        atual = None

        for vertice in vertices:
            if vertice not in processados:

                if atual is None or distancia[vertice] < distancia[atual]:
                    atual = vertice

        # Se a menor distância for infinita, parar
        if atual is None or distancia[atual] == float("inf"):
            break

        # Se encontrou o destino, parar
        if atual == destino:
            break

        # Marca o vértice como processado
        processados.append(atual)

        # Pega os vizinhos do vértice atual
        for aresta in grafo:

            origem_aresta = aresta[0]
            vizinho = aresta[1]
            peso = aresta[2]

            if origem_aresta == atual and vizinho not in processados:

                # Calcula a nova distância
                nova_distancia = distancia[atual] + peso

                # Verifica se encontrou uma distância menor
                if nova_distancia < distancia[vizinho]:

                    # Atualiza a distância do vizinho
                    distancia[vizinho] = nova_distancia

                    # Registra o vértice anterior
                    anterior[vizinho] = atual

    # Verificar se existe caminho até o destino
    if distancia[destino] == float("inf"):
        print(f"Não existe caminho de {origem} até {destino}.")
        print(f"Vértices processados: {processados}")
        return

    # Montar o caminho percorrido
    caminho = []
    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = anterior[atual]

    caminho.reverse()

    # Exibir os resultados
    print("\n--- Resultado do Algoritmo de Dijkstra ---")
    print(f"Vértices processados: {processados}")

    print("\nTabela de distâncias e anteriores:")

    for vertice in vertices:

        valor = distancia[vertice]

        if valor == float("inf"):
            valor_formatado = "∞"

        else:
            valor_formatado = f"{valor:g}"

        antecessor = anterior[vertice]

        if antecessor is None:
            antecessor = "-"

        print(
            f"{vertice}: "
            f"Distância = {valor_formatado} | "
            f"Anterior = {antecessor}"
        )

    print(f"\nMenor caminho: {' -> '.join(caminho)}")
    print(f"Custo total: {distancia[destino]:g}")


CriarGrafo()


while True:

    print("\n1 - Adicionar vértice")
    print("2 - Remover vértice")
    print("3 - Adicionar aresta ponderada")
    print("4 - Remover aresta")
    print("5 - Exibir o grau de cada vértice")
    print("6 - Existe aresta que vai de um vértice para outro")
    print("7 - Listar todos os vizinhos de um vértice")
    print("8 - Verificar se um determinado percurso é possível")
    print("9 - Exibir lista de arestas")
    print("10 - Encontrar menor caminho (Algoritmo de Dijkstra)")
    print("0 - Sair")

    try:
        op = int(input("Digite a opção desejada: "))
    except ValueError:
        print("Opção inválida! Digite um número.")
        continue

    match op:

        case 1:
            print("\n--- Adicionar vértice ---")
            vertice = input("Digite o vértice que deseja: ")
            InserirVertice(vertice)

        case 2:
            print("\n--- Remover vértice ---")
            vertice = input("Digite o vértice que deseja: ")
            RemoverVertice(vertice)

        case 3:
            print("\n--- Adicionar Aresta Ponderada ---")
            vertice = input("Digite o vértice origem: ")
            aresta = input("Digite o vértice destino: ")

            try:
                peso = float(
                    input("Digite o peso da aresta: ").replace(",", ".")
                )

                if peso < 0:
                    print("O peso não pode ser negativo!")

                else:
                    InserirAresta(vertice, aresta, peso)

            except ValueError:
                print("Peso inválido! Digite um número.")

        case 4:
            print("\n--- Remover Aresta ---")
            vertice = input("Digite o vértice origem: ")
            aresta = input("Digite o vértice destino: ")
            RemoverAresta(vertice, aresta)

        case 5:
            print("\n--- Grau de cada Vértice ---")
            CalcularGrau()

        case 6:
            print("\n--- Existe Aresta ---")
            vertice1 = input("Digite o vértice de origem: ")
            vertice2 = input("Digite o vértice de destino: ")
            ExisteAresta(vertice1, vertice2)

        case 7:
            print("\n--- Vizinhos de um Vértice ---")
            vertice = input("Digite o vértice que deseja: ")
            ListarVizinhos(vertice)

        case 8:
            print("\n--- Verificar Percurso ---")
            vertice1 = input("Digite o vértice de origem: ")
            vertice2 = input("Digite o vértice de destino: ")
            VerificarPercurso(vertice1, vertice2)

        case 9:
            ExibirGrafo()

        case 10:
            if not vertices:
                print("O grafo está vazio! Adicione vértices primeiro.")

            else:
                print("\n--- Menor Caminho com Dijkstra ---")
                origem = input("Digite o vértice de origem: ")
                destino = input("Digite o vértice de destino: ")
                AlgoritmoDijkstra(origem, destino)

        case 0:
            print("Programa Encerrado!")
            break

        case _:
            print("Opção inválida!")
