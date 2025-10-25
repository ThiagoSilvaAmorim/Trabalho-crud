### Estoque\_SQLite\_Python

#### **Trabalho de Lógica de Programação**

| Detalhe | Valor |
| :--- | :--- |
| **Aluno** | THIAGO AMORIM |
| **RU (Registro do Aluno)** | 5455805 |
| **Professor** | Jadson Almeida |
| **Disciplina** | Lógica de Programação / Linguagem de Programação (Python) |
| **Tema Abordado** | Aplicação prática de estruturas de controle e variáveis na gestão de dados. |

-----

### 🚀 Visão Geral do Projeto

O projeto **Estoque\_SQLite\_Python** é um sistema console desenvolvido em Python que simula um gerenciamento básico de estoque. Ele foi criado com o objetivo de demonstrar o domínio e a aplicação dos principais conceitos de **Lógica de Programação**, como **variáveis**, **estruturas condicionais**, **laços de repetição** e a manipulação de dados em um banco de dados **SQLite**.

O sistema implementa o ciclo completo de gerenciamento de dados, conhecido como **CRUD (Create, Read, Update, Delete)**, através das seguintes opções de menu:

  * **C**reate (Criar) $\rightarrow$ Opção **1: Adicionar produto**
  * **R**ead (Ler) $\rightarrow$ Opção **3: Consultar**
  * **U**pdate (Atualizar) $\rightarrow$ Opção **4: Atualizar estoque**
  * **D**elete (Excluir) $\rightarrow$ Opção **2: Remover**

-----

### 💡 Conceitos de Lógica de Programação no Código

Este trabalho aborda os seguintes conceitos fundamentais:

#### 1\. Variáveis e Tipos de Dados

O programa utiliza diversas variáveis para armazenar informações do sistema e do estoque:

  * **Variáveis de Conexão:** `connect` e `cursor` (objetos complexos para interagir com o SQLite).
  * **Variáveis de Controle:** `opcaomenu` (inteiro), que armazena a escolha do usuário no menu.
  * **Variáveis de Dados:** `nome` (string/varchar), `quantidade` (int/integer), `validade` (string/varchar) e `id` (int/integer, chave primária).

#### 2\. Laços de Repetição (Loops)

| Laço | Ocorrência | Função no Programa |
| :---: | :--- | :--- |
| **`while True` (Principal)** | Linha 14 | Mantém o programa em execução contínua, exibindo o menu até que a opção **0 (Sair)** seja escolhida. |
| **`while True` (Opção 1)** | Linha 24 | Permite que o usuário **adicione vários produtos** em sequência, melhorando a experiência de uso. |
| **`for item in produtos`** | Linha 67 | Utilizado na **Consulta (Opção 3)** para percorrer a lista de todos os produtos retornados do banco de dados e exibir suas informações linha por linha. |

#### 3\. Estruturas Condicionais (Decisão)

O uso das estruturas condicionais é crucial para o fluxo de execução do programa:

  * **`if / elif / else`:** O bloco principal de decisões (`if opcaomenu == 1`, `elif opcaomenu == 2`, etc.) direciona o programa para a funcionalidade escolhida pelo usuário.
  * **`if len(produtos) == 0`:** Usado na **Consulta (Opção 3)** para decidir se deve exibir a lista de produtos ou a mensagem de "Estoque Vazio".
  * **`if pergunta == "s"`:** Usado na **Adição (Opção 1)** para decidir se continua no laço de inserção de produtos ou retorna ao menu principal.

#### 4\. Manipulação de Dados (SQLite e SQL)

O código demonstra a comunicação com um banco de dados persistente:

  * **`CREATE TABLE`:** Define a estrutura do dado (esquema da tabela).
  * **`INSERT`, `SELECT`, `UPDATE`, `DELETE`:** Comandos SQL usados para realizar as operações de CRUD.
  * **`connect.commit()`:** Garante que todas as alterações feitas na memória sejam **salvas permanentemente** no arquivo `Estoque.db`.
