import pandas as pd
import matplotlib.pyplot as plt


class Investimento:
    def __init__(self, nome, valor, taxa, periodo):
        self.nome = nome
        self.valor = valor
        self.taxa = taxa
        self.periodo = periodo

investimentos = {
    "investimento 1": Investimento('Tesouro Direto', 10000, 0.02, 5),
    "investimento 2": Investimento('CDB', 5000, 0.015, 3),
    "investimento 3": Investimento('LCI', 8000, 0.012, 4),
    "investimento 4": Investimento('LCA', 12000, 0.018, 2),
    "investimento 5": Investimento('Poupança', 3000, 0.005, 6),
    "investimento 6": Investimento('Fundo Imobiliário', 15000, 0.025, 5),
    "investimento 7": Investimento('Ações', 7000, 0.035, 3),
 #   "investimento 8": Investimento('Debêntures', 9000, 0.022, 4),
 #   "investimento 9": Investimento('Tesouro IPCA+', 20000, 0.016, 10),
 #   "investimento 10": Investimento('Tesouro Selic', 6000, 0.011, 2),
 #   "investimento 11": Investimento('Fundo Multimercado', 11000, 0.028, 7)

}
#Criar lista dos objetos em investimentos
l_investimentos = [p.__dict__ for p in investimentos.values()]
#Criar DataFrame
df_investimentos = pd.DataFrame.from_records(l_investimentos, index=investimentos.keys())
df_investimentos['Retorno'] = df_investimentos.apply(lambda l: l.valor * (1 + l.taxa) ** l.periodo, axis=1)

df_investimentos.plot(kind= 'bar', width=0.9, color='orange', y='Retorno', legend='none')

plt.title('RETORNO DOS INVESTIMENTOS')
plt.xlabel('Investimentos')
plt.ylabel('Retorno em R$ (Reais)')

plt.show()
