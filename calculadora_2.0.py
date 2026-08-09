import customtkinter as ctk
"""
Melhorias na calculadora:interface grafica com customtkinter, operações contínuas,
repetição de última operação, backspace, formatação de resultados e tratamento de erros.

"""

class Calculadora:
    def __init__(self):
        self.primeiro_numero = None
        self.operacao = None
        self.ultimo_segundo = None
        self.modo = "digitando"
        self.novo_numero = True
        
        self.janela = ctk.CTk()
        self.janela.title("Calculadora")
        self.janela.geometry("350x500")
        ctk.set_appearance_mode("dark")
        
        self.interface()
    
    def interface(self):
        self.display = ctk.CTkLabel(
            master=self.janela, 
            text="0", 
            font=("Arial", 40),
            width=300,
            height=60
        )
        self.display.grid(row=0, column=0, columnspan=4, pady=20, padx=10)
        
        botoes = [
            ("C", 1, 0), ("⌫", 1, 1), ("%", 1, 2), ("/", 1, 3),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("*", 2, 3),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("-", 3, 3),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("+", 4, 3),
            ("0", 5, 0), (".", 5, 1), ("=", 5, 2, 2),  # = ocupa 2 colunas
        ]
        
        for btn in botoes:
            texto = btn[0]
            linha = btn[1]
            coluna = btn[2]
            colspan = btn[3] if len(btn) > 3 else 1
            

            if texto in "+-*/%=":
                cor = "#3B8ED0"
            elif texto in "C⌫":
                cor = "#C0392B"
            else:
                cor = "#2B2B2B"
            
            botao = ctk.CTkButton(
                master=self.janela,
                text=texto,
                width=70 if colspan == 1 else 150,
                height=60,
                font=("Arial", 20),
                fg_color=cor,
                command=lambda t=texto: self.clicar(t)
            )
            botao.grid(row=linha, column=coluna, columnspan=colspan, padx=5, pady=5)
        
        # Configurar grid para expandir
        for i in range(4):
            self.janela.grid_columnconfigure(i, weight=1)
        for i in range(6):
            self.janela.grid_rowconfigure(i, weight=1)
    
    def clicar(self, texto):
        atual = self.display.cget("text")
        
        if texto in "0123456789":
            if self.modo == "resultado":
                self.display.configure(text=texto)
                self.modo = "digitando"
                self.primeiro_numero = None
                self.operacao = None
            else:
                if self.novo_numero or atual == "0":
                    self.display.configure(text=texto)
                    self.novo_numero = False
                else:
                    self.display.configure(text=atual + texto)
        
        elif texto == ".":
            if "." not in atual:
                self.display.configure(text=atual + ".")
        
        elif texto in "+-*/%":
            if self.operacao is not None and self.primeiro_numero is not None and self.modo == "digitando":
                segundo = float(atual)
                resultado = self.calcular(self.primeiro_numero, segundo, self.operacao)
                self.display.configure(text=self.formatar(resultado))
                self.primeiro_numero = resultado
            else:
                self.primeiro_numero = float(atual)
            
            self.operacao = texto
            self.novo_numero = True
            self.modo = "digitando"
        

        elif texto == "=":
            if self.operacao is None or self.primeiro_numero is None:
                return
            
            if self.modo == "resultado":

                segundo = self.ultimo_segundo
            else:
                segundo = float(atual)
                self.ultimo_segundo = segundo
            
            resultado = self.calcular(self.primeiro_numero, segundo, self.operacao)
            self.display.configure(text=self.formatar(resultado))
            self.primeiro_numero = resultado
            self.modo = "resultado"
        

        elif texto == "C":
            self.display.configure(text="0")
            self.primeiro_numero = None
            self.operacao = None
            self.ultimo_segundo = None
            self.modo = "digitando"
            self.novo_numero = True
        

        elif texto == "⌫":
            if len(atual) > 1:
                self.display.configure(text=atual[:-1])
            else:
                self.display.configure(text="0")
    
    def calcular(self, num1, num2, op):
        """Função separada para fazer as contas"""
        if op == "+":
            return num1 + num2
        elif op == "-":
            return num1 - num2
        elif op == "*":
            return num1 * num2
        elif op == "/":
            if num2 == 0:
                return "Erro"
            return num1 / num2
        elif op == "%":
            if num2 == 0:
                return "Erro"
            return num1 % num2
        return num1
    
    def formatar(self, valor):
        """Formata o resultado para mostrar no display"""
        if valor == "Erro":
            return "Erro"

        if isinstance(valor, float) and valor.is_integer():
            return str(int(valor))

        if isinstance(valor, float):
            return str(round(valor, 8)).rstrip('0').rstrip('.')
        return str(valor)
    
    def rodar(self):
        self.janela.mainloop()


if __name__ == "__main__":
    calc = Calculadora()
    calc.rodar()