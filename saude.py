import numpy
import pandas

class Paciente:
    def __init__(self, nome, idade, sexo, peso, altura):
        self.nome = nome
        self.idade = idade
        self.sexo = sexo
        self.peso = peso
        self.altura = altura


paciente = {
    "paciente 1": Paciente ('José', 70, 'M', 62, 1.68),
    "paciente 2": Paciente ('Maria', 45, 'F', 64, 1.62),
    "paciente 3": Paciente ('Augusto', 48, 'M', 68, 1.72),
    "paciente 4": Paciente ('Vanessa', 35, 'F', 58, 1.57),
    "paciente 5": Paciente ('Miltom', 40, 'M', 90, 1.65)
}
#Lista
l_pacientes = [p.__dict__ for p in paciente.values()]
#Data Frame
df_pacientes = pandas.DataFrame.from_records(l_pacientes, index=paciente.keys())
# Calculando o IMC - Indice de Massa Corporal
df_pacientes['IMC'] = df_pacientes.apply(lambda i: i.peso / i.altura ** 2, axis=1)
# Calculando a média
media = numpy.mean(df_pacientes['IMC'])
# Calcular Sobrepeso
sobrepeso = df_pacientes[df_pacientes['IMC']>25]
#Calcular Percentual
percentual = len(sobrepeso)/len(df_pacientes)*100

print(f'\nBANCO DE PACIENTES:\n{df_pacientes}')
print(f'\nPacientes com sobrepeso:\n {sobrepeso}')
print (f'Percentual de pacientes com sobrepeso: {percentual}')
