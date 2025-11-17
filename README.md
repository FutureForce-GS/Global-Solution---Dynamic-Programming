# 📘 Global Solution – Dynamic Programming

## **Otimização de Portfólio de Projetos (0/1 Knapsack)**

### **Disciplina:** Dynamic Programming

### **Curso:** Engenharia de Software – FIAP 2025

### **Professor:** Marcelo Amorim

---

## 👥 Integrantes do Grupo
| Nome Completo | RM |
|----------------|----|
| Guilherme Araujo de Carvalho | 558926 |
| João Victor Soave  | 557595 |
| Maria Alice Freitas Araújo | 557516 |

---

# 🎯 Introdução e Contextualização do Problema

No cenário do **Futuro do Trabalho**, empresas de consultoria e tecnologia precisam otimizar o uso de seus recursos mais valiosos: as **horas de especialistas altamente qualificados**. A capacidade desses profissionais é limitada, e cada projeto demanda um volume específico desse recurso, oferecendo em troca um valor estratégico ou financeiro.

Este desafio consiste em determinar **quais projetos maximizarão o valor total entregue**, respeitando o limite de horas disponível. Trata-se de uma aplicação direta do clássico problema de **Otimização por Mochila 0/1 (0/1 Knapsack Problem)**, estudado ao longo da disciplina.

---

# 🧩 O Problema da Mochila

O problema da mochila visa selecionar um subconjunto de itens (neste caso, projetos), cada um com:

* **Valor (V)**: lucro/impacto estratégico do projeto;
* **Custo (E)**: quantidade de Horas-Especialista necessárias.

A soma das horas não pode ultrapassar a capacidade total **C**, e o objetivo é maximizar a soma dos valores escolhidos.

A formulação matemática é:

```
Maximize  Σ V[i]
Sujeito a Σ E[i] ≤ C
Cada projeto i ∈ {0,1}
```

---

# 📊 Dados Utilizados no Projeto

Para demonstração, foi utilizada a seguinte lista de projetos:

| Projeto | Valor (V) | Horas (E) |
| ------- | --------- | --------- |
| A       | 12        | 4         |
| B       | 10        | 3         |
| C       | 7         | 2         |
| D       | 4         | 3         |

Capacidade total de horas: **C = 10**

---

# 🛠️ Estrutura do Projeto

Este projeto apresenta **quatro estratégias de implementação do Knapsack 0/1**, cada uma em forma de função distinta:

1. **Greedy (Gulosa)**
2. **Recursiva Pura**
3. **Programação Dinâmica Top-Down (Memoização)**
4. **Programação Dinâmica Bottom-Up (Iterativa)**

O arquivo principal do projeto é:
📄 `app.py`

---

# 🧠 Fase 1 — Estratégia Gulosa (Greedy)

Esta abordagem prioriza projetos pela razão **Valor/Horas (V/E)**, escolhendo sempre o mais "eficiente" até que a capacidade se esgote.

### ✔ Vantagens

* Implementação simples.
* Executa rapidamente.

### ❌ Desvantagens

* **Não garante solução ótima.**

### 🧪 Exemplo onde falha

Com itens:

* I1: (60,10)
* I2: (100,20)
* I3: (120,30)
* Capacidade = 50

A solução ótima é **I2 + I3 = 220**.
A solução gulosa retorna apenas **160**.

---

# 🧠 Fase 2 — Solução Recursiva Pura

Esta técnica considera **todas as combinações possíveis** de projetos.

### ✔ Vantagens

* Sempre encontra a solução ótima.

### ❌ Desvantagens

* Muito lenta: **O(2ⁿ)**.
* Recalcula subproblemas desnecessários.

### Recorrência:

```
MaxValor(i, c) = max(
    MaxValor(i - 1, c),
    V[i] + MaxValor(i - 1, c - E[i])
)
```

---

# 🧠 Fase 3 — Programação Dinâmica Top-Down (Memoização)

O mesmo algoritmo recursivo, mas armazenando os resultados já calculados.

### ✔ Vantagens

* Reduz drasticamente o tempo.
* Apenas **n × C** subproblemas são resolvidos.

### Complexidade

* **Tempo:** O(n × C)
* **Espaço:** O(n × C)

---

# 🧠 Fase 4 — Programação Dinâmica Bottom-Up (Iterativa)

Constrói-se uma tabela **T[n+1][C+1]** onde cada célula indica o melhor valor possível considerando os primeiros *i* itens.

### ✔ Vantagens

* Sempre encontra a solução ótima.
* Extremamente eficiente.

### Complexidade

* **Tempo:** O(n × C)
* **Espaço:** O(n × C)

### Também permite reconstruir a lista de projetos selecionados.

---

# 🔍 Comparação Entre as Abordagens

| Estratégia      | Correta?     | Complexidade | Observações                    |
| --------------- | ------------ | ------------ | ------------------------------ |
| Greedy          | ❌ (em geral) | O(n log n)   | Apenas heurística              |
| Recursiva       | ✔            | O(2ⁿ)        | Impraticável para muitos itens |
| Top-Down (Memo) | ✔            | O(nC)        | Eficiente                      |
| Bottom-Up       | ✔            | O(nC)        | Mais usada na prática          |

---

# 🧪 Casos de Teste

O projeto implementa **4+ casos de teste**, incluindo:

1. Dados principais do enunciado (
   A,B,C,D com C=10)
2. Capacidade muito pequena
3. Projeto com horas = 0 (para testar robustez)
4. Caso clássico onde a estratégia gulosa falha

Todos os testes estão implementados no final do arquivo `.py`.

---

# 📈 Tabelas de Complexidade

A seguir estão as tabelas detalhadas de complexidade de **tempo** e **espaço** para cada uma das quatro abordagens implementadas.

## 🕒 Complexidade de Tempo

| Estratégia            | Complexidade de Tempo | Explicação                                                          |
| --------------------- | --------------------- | ------------------------------------------------------------------- |
| Greedy                | **O(n log n)**        | Ordena os projetos pela razão V/E e faz uma varredura linear        |
| Recursiva Pura        | **O(2ⁿ)**             | Explora todas as combinações possíveis (árvore binária de escolhas) |
| Top-Down (Memoização) | **O(n × C)**          | Cada subproblema (i,c) é resolvido no máximo uma vez                |
| Bottom-Up             | **O(n × C)**          | Percorre toda a tabela iterativamente                               |

## 💾 Complexidade de Espaço

| Estratégia            | Complexidade de Espaço | Justificativa                                                       |
| --------------------- | ---------------------- | ------------------------------------------------------------------- |
| Greedy                | **O(n)**               | Armazena apenas a lista de projetos ordenados                       |
| Recursiva Pura        | **O(n)**               | Pilha de chamadas recursivas pode chegar a n níveis                 |
| Top-Down (Memoização) | **O(n × C)**           | Tabela de memoização armazena resultados para todos os subproblemas |
| Bottom-Up             | **O(n × C)**           | Necessário manter tabela bidimensional para reconstrução da solução |

# ▶️ Como Executar

### Com Python 3.10+

```bash
python app.py
```

Nenhuma dependência externa é necessária.

---

# 📂 Estrutura do Repositório

```
📁 Global-Solution---Dynamic-Programming-main/
│── app.py
└── README.md

```

---

# 📝 Conclusão

Este projeto demonstra de forma prática o poder das abordagens de **Programação Dinâmica** na otimização real de alocação de recursos. A comparação entre Greedy, Recursiva, Top-Down e Bottom-Up evidencia o impacto que a escolha do algoritmo tem no desempenho e na qualidade das soluções encontradas.

Essa é uma implementação completa, testada e alinhada com todas as exigências da Global Solution.

---

**FIAP – 2025**
