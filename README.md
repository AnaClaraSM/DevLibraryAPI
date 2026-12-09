# DevLibrary API
API de gerenciamento de uma biblioteca pessoal de tecnologia

## Descrição

O DevLibrary é uma API para gerenciamento de uma biblioteca pessoal de livros de tecnologia. Posteriormente, outras aplicações poderão consumir essa API para apresentar os livros, cadastrar novos exemplares e organizar o progresso de leitura.

## Requisitos do recurso

Cada livro deverá possuir, no mínimo, as seguintes informações:

| Atributo | Descrição |
| :--- | :--- |
| **ID** | Identificador único |
| **ISBN** | Código numérico de padronização internacional |
| **Título** | Nome do livro |
| **Autor** | Autor da obra |
| **Categoria** | Assunto principal |
| **Total de páginas** | Quantidade de páginas |
| **Páginas lidas** | Progresso de leitura |

## Requisitos funcionais

| ID | Funcionalidade | Prioridade |
| :--- | :--- | :--- |
| **RF01** | Listar todos os livros | Obrigatória |
| **RF02** | Consultar um livro específico | Obrigatória |
| **RF03** | Cadastrar um livro | Obrigatória |
| **RF04** | Excluir um livro | Obrigatória |
| **RF05** | Atualizar o progresso de leitura | Complementar |
| **RF06** | Filtrar livros por categoria | Complementar |
| **RF07** | Calcular o percentual de leitura | Complementar |

## Regras de Negócio

| ID | Regra |
| :--- | :--- |
| **RN01** | Cada livro deve possuir um identificador único. |
| **RN02** | Não é permitido cadastrar um livro sem título. |
| **RN03** | O total de páginas deve ser maior que zero. |
| **RN04** | A quantidade de páginas lidas não pode ser negativa. |
| **RN05** | A quantidade de páginas lidas não pode exceder o total de páginas. |
| **RN06** | Uma operação sobre um livro inexistente deve receber uma resposta adequada. |

## Contrato da API

### Listar livros
* **Método:** `GET`
* **Caminho:** `https://devlibraryapi.com.br/livros`
* **Entrada:** `None`
* **Resposta:** `livros = [livro1={...}, livro2={...}, ..., livroN={...}]` (`200 OK`)
* **Erros:** `404 Not Found` (recurso/lista não encontrado)

---

### Consultar um livro
* **Método:** `GET`
* **Caminho:** `https://devlibraryapi.com.br/livros/{id}`
* **Entrada:** `id`
* **Resposta:** `livro = {titulo...}` (`200 OK`)
* **Erros:** `404 Not Found` (livro não encontrado/inexistente)

---

### Cadastrar livro
* **Método:** `POST`
* **Caminho:** `https://devlibraryapi.com.br/livros/{id}`
* **Entrada:** `livro` (objeto)
* **Resposta:** `livro = {titulo...}` (ou `None`) (`201 Created`)
* **Erros:** `400 Bad Request` (parâmetros ou atributos obrigatórios ausentes, nulos ou com valores inválidos)

---

### Excluir livro
* **Método:** `DELETE`
* **Caminho:** `https://devlibraryapi.com.br/livros/{id}`
* **Entrada:** `id`
* **Resposta:** `livro = {titulo...}` (ou `None`) (`200 OK`)
* **Erros:** `404 Not Found` (livro não encontrado/inexistente)

---

### Atualizar progresso
* **Método:** `PATCH`
* **Caminho:** `https://devlibraryapi.com.br/livros/{id}`
* **Entrada:** `novo_progresso`
* **Resposta:** `livro = {titulo...}` (ou `None`) (`200 OK`)
* **Erros:** 
  * `400 Bad Request` (progresso ausente, nulo ou com valor inválido)
  * `404 Not Found` (livro não encontrado/inexistente)