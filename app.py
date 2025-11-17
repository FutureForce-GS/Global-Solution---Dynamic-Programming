"""
INTEGRANTES:
NOME: Guilherme Araujo de Carvalho                 RM: 558926
NOME: João Victor Soave                            RM: 557595
NOME: Maria Alice Freitas Araújo                   RM: 557516


IMPLEMENTAÇÕES DO PROBLEMA 0/1 KNAPSACK (OTIMIZAÇÃO DE PORTFÓLIO DE PROJETOS)

- greedy_knapsack: Estratégia Gulosa (V/E)
- recursive_knapsack: Solução Recursiva Pura
- memoized_knapsack: PD Top-Down (Memoização)
- bottom_up_knapsack: PD Bottom-Up (Iterativa)

Cada função retorna uma tupla (valor_total_maximo:int, projetos_selecionados:List[str]).

Inclui também casos de teste e análise teórica de complexidade (comentários).
"""

from dataclasses import dataclass
from typing import List, Tuple, Dict

@dataclass
class Project:
    name: str
    value: int  # V
    hours: int  # E (custo)


def greedy_knapsack(projects: List[Project], capacity: int) -> Tuple[int, List[str]]:
    """
    Estratégia Gulosa: seleciona projetos por maior razão value/hours (V/E) até esgotar a capacidade.
    Observação: não garante otimalidade em geral (é heurística).

    Retorna: (valor_total, lista_de_nomes_projetos)
    Complexidade de tempo: O(n log n) devido à ordenação.
    """
    # Evita dividir por zero (projeto sem horas) — trata como altíssima prioridade se value>0
    projects_sorted = sorted(projects, key=lambda p: (p.value / p.hours) if p.hours > 0 else float('inf'), reverse=True)

    remaining = capacity
    total_value = 0
    selected = []

    for p in projects_sorted:
        if p.hours <= remaining and p.hours > 0:
            selected.append(p.name)
            remaining -= p.hours
            total_value += p.value
    return total_value, selected


def recursive_knapsack(projects: List[Project], capacity: int) -> Tuple[int, List[str]]:
    """
    Solução recursiva pura (exata), explora todas as combinações.
    Retorna o valor máximo e a lista de projetos escolhidos.

    Complexidade de tempo: O(2^n) no pior caso (exponencial).
    """
    n = len(projects)

    def rec(i: int, c: int) -> Tuple[int, List[str]]:
        # i: índice do projeto atual (0..n-1)
        if i < 0 or c <= 0:
            return 0, []

        p = projects[i]
        # Caso: não incluir o projeto i
        val_excl, items_excl = rec(i-1, c)

        # Caso: incluir o projeto i (se couber)
        val_incl, items_incl = 0, []
        if p.hours <= c:
            val_sub, items_sub = rec(i-1, c - p.hours)
            val_incl = p.value + val_sub
            items_incl = items_sub + [p.name]

        if val_incl > val_excl:
            return val_incl, items_incl
        else:
            return val_excl, items_excl

    return rec(n-1, capacity)


def memoized_knapsack(projects: List[Project], capacity: int) -> Tuple[int, List[str]]:
    """
    Programação Dinâmica Top-Down com Memoização.
    Armazena resultados de subproblemas (i, c) em um dicionário para evitar recomputação.

    Complexidade de tempo: O(n * C) (cada par i,c calculado no máximo uma vez).
    Complexidade de espaço: O(n * C) (tabela de memoização).
    """
    n = len(projects)
    memo: Dict[Tuple[int, int], Tuple[int, List[str]]] = {}

    def rec(i: int, c: int) -> Tuple[int, List[str]]:
        if i < 0 or c <= 0:
            return 0, []
        if (i, c) in memo:
            return memo[(i, c)]

        p = projects[i]
        val_excl, items_excl = rec(i-1, c)

        val_incl, items_incl = 0, []
        if p.hours <= c:
            val_sub, items_sub = rec(i-1, c - p.hours)
            val_incl = p.value + val_sub
            items_incl = items_sub + [p.name]

        if val_incl > val_excl:
            memo[(i, c)] = (val_incl, items_incl)
        else:
            memo[(i, c)] = (val_excl, items_excl)
        return memo[(i, c)]

    return rec(n-1, capacity)


def bottom_up_knapsack(projects: List[Project], capacity: int) -> Tuple[int, List[str]]:
    """
    Programação Dinâmica Bottom-Up (iterativa).
    Constrói uma tabela T de tamanho (n+1) x (capacity+1) onde T[i][c] = valor máximo
    considerando os primeiros i projetos (i entre 0 e n) com capacidade c.

    Retorna o valor máximo e os nomes dos projetos selecionados (reconstrução via backtracking).

    Complexidade de tempo: O(n * C)
    Complexidade de espaço: O(n * C) (pode ser reduzida a O(C) se só pedirmos o valor, mas não a lista de itens)
    """
    n = len(projects)
    # T[i][c] = valor max usando os primeiros i projetos (i de 0..n)
    # usamos (n+1) x (capacity+1)
    T = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        p = projects[i-1]
        for c in range(0, capacity + 1):
            # não pegar o projeto i-1
            val_excl = T[i-1][c]
            val_incl = 0
            if p.hours <= c:
                val_incl = p.value + T[i-1][c - p.hours]
            T[i][c] = max(val_excl, val_incl)

    # Reconstruir a lista de itens escolhidos
    res_value = T[n][capacity]
    selected = []
    c = capacity
    for i in range(n, 0, -1):
        if T[i][c] != T[i-1][c]:
            # projeto i-1 foi incluído
            selected.append(projects[i-1].name)
            c -= projects[i-1].hours
    selected.reverse()
    return res_value, selected


# ----------------------
# Casos de Teste (pelo menos 4)
# ----------------------
if __name__ == "__main__":
    # Dados do enunciado
    projects_example = [
        Project("A", 12, 4),
        Project("B", 10, 3),
        Project("C", 7, 2),
        Project("D", 4, 3),
    ]
    capacity_example = 10

    print("Dados de exemplo (C=10): A(12,4), B(10,3), C(7,2), D(4,3)")

    # 1) Greedy
    g_val, g_sel = greedy_knapsack(projects_example, capacity_example)
    print("Greedy -> Valor:", g_val, "Projetos:", g_sel)

    # 2) Recursiva pura
    r_val, r_sel = recursive_knapsack(projects_example, capacity_example)
    print("Recursiva Pura -> Valor:", r_val, "Projetos:", r_sel)

    # 3) Memoizada
    m_val, m_sel = memoized_knapsack(projects_example, capacity_example)
    print("Top-Down Memoizada -> Valor:", m_val, "Projetos:", m_sel)

    # 4) Bottom-Up
    b_val, b_sel = bottom_up_knapsack(projects_example, capacity_example)
    print("Bottom-Up -> Valor:", b_val, "Projetos:", b_sel)

    # Casos adicionais para testar corretamente (pelo menos 4 casos no total)
    # Caso 2: capacidade pequena
    projects_case2 = [Project("P1", 5, 5), Project("P2", 4, 4), Project("P3", 3, 3)]
    cap2 = 5
    print("\nCaso 2 - capacidade 5:")
    print("Bottom-Up:", bottom_up_knapsack(projects_case2, cap2))

    # Caso 3: projeto com peso 0 (tratamento especial na gulosa)
    projects_case3 = [Project("X", 10, 0), Project("Y", 6, 3), Project("Z", 6, 3)]
    cap3 = 3
    print("\nCaso 3 - projeto com hours=0:")
    print("Greedy:", greedy_knapsack(projects_case3, cap3))
    print("Bottom-Up:", bottom_up_knapsack(projects_case3, cap3))

    # Caso 4: cenário onde gulosa falha — itens com melhor relação mas subótima combinatória
    # Exemplo clássico: capacidade 50, itens: (value, weight) = (60,10), (100,20), (120,30)
    # Greedy by ratio picks (60/10=6),(100/20=5),(120/30=4) -> might work here, but will still
    # provide a demonstrative case where combinations matter.
    projects_case4 = [Project("I1", 60, 10), Project("I2", 100, 20), Project("I3", 120, 30)]
    cap4 = 50
    print("\nCaso 4 - clásssico (demonstrar falha da gulosa quando aplicável):")
    print("Greedy:", greedy_knapsack(projects_case4, cap4))
    print("Bottom-Up:", bottom_up_knapsack(projects_case4, cap4))

    # Validações por assertions (garante que as PD retornam o mesmo valor exato)
    assert b_val == m_val == r_val, "PD e recursiva devem concordar no valor ótimo (exemplo)"

    print("\nTodos os testes executados com sucesso.\n")

# ----------------------
# Análise de Complexidade (resumo):
# ----------------------
# - Greedy: O(n log n) tempo (ordenação), O(n) espaco para lista de seleção.
# - Recursiva pura: O(2^n) tempo (explosivo), O(n) espaco de pilha (recursao).
# - Memoizada (Top-Down): O(n * C) tempo e espaco, onde C = capacidade maxima (horas).
# - Bottom-Up (Iterativa): O(n * C) tempo e O(n * C) espaco (pode reduzir espaco para O(C) se
#   não precisarmos reconstruir a s lista de itens).
# ----------------------