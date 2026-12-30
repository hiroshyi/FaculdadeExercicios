import pandas as pd

class Imovel():
    def __init__(self, nome, quartos, suites):
        self.nome = nome
        self.quartos = quartos
        self.suites = suites

imoveis = {
    'casarao 1': Imovel('Casarão Primavera', 4, 3),
    'casarao 2': Imovel('Casarão da Serra', 5, 2),
    'casarao 1': Imovel('Casarão Rumores', 3, 3),
    'mansao 1': Imovel('Casa Rosada', 12, 6),
    'mansao 2': Imovel('Pompéia', 9, 2)
}
#Cria uma lista contendo todos os imóveis
l_imoveis = [p.__dict__ for p in imoveis.values()]
#Criar dataFrame
df=pd.DataFrame.from_records(l_imoveis, index=imoveis.keys())
#Organizar pela quantidade de quartos
ordenado = df.sort_values(by='quartos', ascending=False)

print(ordenado)
