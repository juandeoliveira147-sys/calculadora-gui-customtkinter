# calculadora-gui-customtkinter

Calculadora desenvolvida em Python com interface gráfica utilizando CustomTkinter.

O projeto representa uma evolução de uma calculadora executada pelo terminal para uma aplicação com interface gráfica, incorporando operações contínuas, repetição da última operação, backspace, formatação dos resultados e tratamento de divisão por zero.

## Funcionalidades

* Interface gráfica em modo escuro
* Operações matemáticas:

  * Adição
  * Subtração
  * Multiplicação
  * Divisão
  * Módulo (`%`)
* Operações contínuas
* Repetição da última operação ao pressionar `=`
* Botão para limpar a calculadora (`C`)
* Botão de backspace (`⌫`)
* Utilização de números decimais
* Formatação dos resultados
* Tratamento de divisão por zero
* Display para visualização dos números e resultados
* Interface organizada em formato de calculadora

## Tecnologias utilizadas

* Python
* CustomTkinter
* Programação Orientada a Objetos
* `lambda` para associação dos botões às ações
* Manipulação de eventos da interface gráfica

## Interface

A aplicação possui uma interface gráfica dividida em:

* Display para exibição dos valores
* Botões numéricos
* Operadores matemáticos
* Botões de controle
* Botão de resultado

A interface utiliza o modo escuro disponibilizado pelo CustomTkinter.

## Operações

A calculadora suporta as seguintes operações:

| Operação      | Símbolo |
| ------------- | ------- |
| Adição        | `+`     |
| Subtração     | `-`     |
| Multiplicação | `*`     |
| Divisão       | `/`     |
| Módulo        | `%`     |

Também é possível utilizar números decimais.

## Operações contínuas

A calculadora permite realizar operações em sequência sem precisar reiniciar a operação anterior.

Por exemplo:

```text
10 + 5 * 2
```

A aplicação calcula a operação anterior quando um novo operador é selecionado, permitindo continuar utilizando o resultado.

## Repetição da última operação

Depois de realizar uma operação, pressionar `=` novamente reutiliza o segundo número utilizado anteriormente.

Exemplo:

```text
5 + 3 = 8
= 11
= 14
```

Nesse caso, a calculadora continua utilizando a operação `+ 3`.

## Backspace

O botão `⌫` remove o último caractere exibido no display.

Exemplo:

```text
12345
1234
123
12
1
0
```

## Tratamento de erros

A divisão e o módulo por zero são tratados pela aplicação.

Exemplo:

```text
10 / 0
```

Resultado:

```text
Erro
```

## Formatação dos resultados

A aplicação possui uma função específica para formatar os resultados exibidos no display.

Valores como:

```text
10.0
```

são exibidos como:

```text
10
```

Enquanto números decimais são arredondados para uma quantidade limitada de casas para evitar resultados excessivamente longos no display.
# Demostração
<img width="360" height="532" alt="Captura de tela 2026-08-09 094809" src="https://github.com/user-attachments/assets/369ea8cb-efcf-45cf-876d-960f74374bb3" />

## Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/juandeoliveira147-sys/calculadora-customtkinter.git
```

### 2. Entre na pasta do projeto

```bash
cd calculadora-gui-customtkinter
```

### 3. Instale o CustomTkinter

```bash
pip install customtkinter
```

### 4. Execute o programa

```bash
python calculadora_2.0.py
```

## Estrutura principal

```text
calculadora.py
```

O programa utiliza uma classe principal chamada `Calculadora`, responsável pela criação da janela, interface, processamento dos botões, cálculos e execução da aplicação.

### Principais métodos

| Método        | Responsabilidade                 |
| ------------- | -------------------------------- |
| `__init__()`  | Inicializa os estados e a janela |
| `interface()` | Cria o display e os botões       |
| `clicar()`    | Processa as ações dos botões     |
| `calcular()`  | Executa as operações matemáticas |
| `formatar()`  | Formata os resultados            |
| `rodar()`     | Inicia o loop da interface       |

## Objetivos de aprendizado

Este projeto foi desenvolvido para praticar:

* Criação de interfaces gráficas em Python
* CustomTkinter
* Programação Orientada a Objetos
* Classes e métodos
* Gerenciamento de estado da aplicação
* Eventos e callbacks
* Organização de código
* Tratamento de erros
* Operações matemáticas
* Manipulação de strings
* Estruturas condicionais
* Desenvolvimento de aplicações desktop

## Evolução do projeto

Este projeto representa uma evolução de uma calculadora inicialmente desenvolvida no terminal.

A versão gráfica adiciona uma nova camada à aplicação, permitindo transformar a lógica de uma calculadora de linha de comando em uma aplicação desktop com interface visual.

O foco desta versão foi aprender os fundamentos de desenvolvimento de interfaces gráficas antes de avançar posteriormente para aplicações web e outras tecnologias de front-end.
# versão anterior da calculadora
[calculadora_1.0](https://github.com/juandeoliveira147-sys/python-calculadora)

## Possíveis melhorias futuras

Algumas funcionalidades que podem ser adicionadas em versões futuras:

* Histórico de operações
* Botões de operações científicas
* Teclado físico como entrada
* Alternância entre temas
* Redimensionamento mais elaborado da interface
* Testes automatizados
* Separação da lógica matemática e da interface em módulos diferentes
* Empacotamento da aplicação como executável

## Autor

**Juan de Oliveira**

GitHub:
https://github.com/juandeoliveira147-sys

