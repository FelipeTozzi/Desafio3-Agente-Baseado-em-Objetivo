import time
from collections import deque

def criar_labirinto():
    return [
        [1,1,1,1,1,1,1,1,1,1],
        [1,'E',0,0,1,0,0,0,0,1],
        [1,0,1,0,1,0,1,1,0,1],
        [1,0,1,0,0,0,1,0,0,1],
        [1,0,1,1,1,0,1,0,1,1],
        [1,0,0,0,1,0,0,0,0,1],
        [1,1,1,0,1,1,1,1,0,1],
        [1,0,0,0,0,0,0,1,0,1],
        [1,0,1,1,1,1,0,0,'S',1],
        [1,1,1,1,1,1,1,1,1,1]
    ]

def imprimir_labirinto(lab):
    for linha in lab:
        for valor in linha:
            if valor == 1:
                print("█", end="")
            elif valor == 0:
                print(" ", end="")
            elif valor == 'E':
                print("E", end="")
            elif valor == 'S':
                print("S", end="")
            elif valor == 'R':
                print("R", end="")
        print()

def encontrar_posicao(lab, alvo):
    for i in range(len(lab)):
        for j in range(len(lab[0])):
            if lab[i][j] == alvo:
                return (i, j)
    return None

def bfs(lab, inicio, objetivo):
    movimentos = [(-1,0), (1,0), (0,-1), (0,1)]
    fila = deque()
    fila.append((inicio, [inicio]))
    visitados = set()

    while fila:
        (x, y), caminho = fila.popleft()

        if (x, y) == objetivo:
            return caminho

        for dx, dy in movimentos:
            nx, ny = x + dx, y + dy

            if (0 <= nx < len(lab) and
                0 <= ny < len(lab[0]) and
                lab[nx][ny] != 1 and
                (nx, ny) not in visitados):

                visitados.add((nx, ny))
                fila.append(((nx, ny), caminho + [(nx, ny)]))

    return None

def mover_agente(lab, caminho, objetivo):
    for pos in caminho:
        x, y = pos

        # Limpa posição anterior do robô
        for i in range(len(lab)):
            for j in range(len(lab[0])):
                if lab[i][j] == 'R':
                    lab[i][j] = 0

        # Move robô
        if lab[x][y] != 'S' and lab[x][y] != 'E':
            lab[x][y] = 'R'
        
        print(f"Posição do robô: ({x}, {y})\n")
        print(f"Posição da saída: {objetivo}\n")

        print("Labirinto atualizado:")
        imprimir_labirinto(lab)

        input("Pressione Enter para o próximo passo...\n")
        print("\n") 

labirinto = criar_labirinto()

inicio = encontrar_posicao(labirinto, 'E')
objetivo = encontrar_posicao(labirinto, 'S')

caminho = bfs(labirinto, inicio, objetivo)

if caminho:
    mover_agente(labirinto, caminho, objetivo)
    print("Objetivo alcançado!")
else:
    print("Não foi possível encontrar um caminho.")