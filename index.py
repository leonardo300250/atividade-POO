# 1. Classe Pessoa


class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Olá, meu nome é {self.nome} e tenho {self.idade} anos.")



# 2. Classe Carro


class Carro:
    def __init__(self, modelo, ano, velocidade=0):
        self.modelo = modelo
        self.ano = ano
        self.velocidade = velocidade

    def acelerar(self):
        self.velocidade += 10
        print(f"O carro acelerou. Velocidade atual: {self.velocidade} km/h")

    def frear(self):
        if self.velocidade > 0:
            self.velocidade -= 10
        print(f"O carro freou. Velocidade atual: {self.velocidade} km/h")



# 3. Classe Conta


class Conta:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R${valor} realizado. Saldo atual: R${self.saldo}")

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Saque de R${valor} realizado. Saldo atual: R${self.saldo}")
        else:
            print("Saldo insuficiente!")



# 4. Classe Animal com método falar()


class Animal:
    def falar(self):
        print("O animal faz um som.")



# 5. Classe Produto com método desconto()


class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def desconto(self, percentual):
        valor_desconto = self.preco * (percentual / 100)
        novo_preco = self.preco - valor_desconto
        print(f"Preço com desconto: R${novo_preco:.2f}")



# 6. Classe Livro


class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def exibir_detalhes(self):
        print(f"Livro: {self.titulo} | Autor: {self.autor}")



# 7. Classe Aluno


class Aluno:
    def __init__(self, nome, nota):
        self.nome = nome
        self.nota = nota

    def resultado(self):
        print(f"{self.nome} está Aprovado!" if self.nota >= 7 else f"{self.nome} foi Reprovado.")



# 8. Classe Calculadora


class Calculadora:
    def somar(self, a, b):
        return a + b

    def subtrair(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        return a / b if b != 0 else "Erro: divisão por zero!"



# 9. Classe Funcionario e Gerente (Herança)


class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario


class Gerente(Funcionario):
    def __init__(self, nome, salario, setor):
        super().__init__(nome, salario)
        self.setor = setor



# 10. Classe Retangulo


class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura


if __name__ == "__main__":
    p = Pessoa("Leo", 20)
    p.apresentar()

    c = Carro("Fusca", 1970)
    c.acelerar()
    c.frear()

    conta = Conta(100)
    conta.depositar(50)
    conta.sacar(30)

    prod = Produto("Mouse", 100)
    prod.desconto(20)

    livro = Livro("Dom Casmurro", "Machado de Assis")
    livro.exibir_detalhes()

    aluno = Aluno("Marcos", 6.5)
    aluno.resultado()

    calc = Calculadora()
    print(calc.somar(5, 3))

    g = Gerente("Ana", 5000, "TI")
    print(g.nome, g.salario, g.setor)

    r = Retangulo(10, 5)
    print("Área do retângulo:", r.area())
