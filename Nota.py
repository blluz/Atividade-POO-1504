class Veiculo:
    def __init__(self, modelo, ano, preco):
        self.modelo = modelo
        self.ano = ano
        self.preco = preco

    def calcular_imposto(self):
        return self.preco * 0.10


class Carro(Veiculo):
    def __init__(self, modelo, ano, preco, marca):
        super().__init__(modelo, ano, preco)
        self.marca = marca

    def desconto(self):
        
        return self.preco * 0.05

class Moto(Veiculo):
    def __init__(self, modelo, ano, preco, cilindrada):
        super().__init__(modelo, ano, preco)
        self.cilindrada = cilindrada

    def calcular_imposto(self):
        return self.preco * 0.05


meu_carro = Carro("Civic", 2022, 120000.0, "Honda")
minha_moto = Moto("CB 500F", 2023, 40000.0, 500)



print(f"Veículo: {meu_carro.marca} {meu_carro.modelo}")
print(f"Imposto do Carro: R$ {meu_carro.calcular_imposto():.2f}")
print(f"Desconto disponível: R$ {meu_carro.desconto():.2f}\n")
print(f"Veículo: Moto {minha_moto.modelo} ({minha_moto.cilindrada}cc)")
print(f"Imposto da Moto: R$ {minha_moto.calcular_imposto():.2f}")