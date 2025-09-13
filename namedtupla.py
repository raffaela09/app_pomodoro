#namedtuples - tuplas imutaveis com nomes para valores
#Usamos namedtuples para criar classes de objetos que sao apenas um
#Agrupamento de atributos, como classes normais, sem metodos, ou registros de
#bases de dados, etc
#namedtuples sao imutaveis assim como as tuplas
#classe para atributos apenas, para registros de banco de dados
#quando se quer trabalhar com dados apenas
#seria uma tupla, que para cada indice, possui um nome
#onde quer representar alguma coisa, de uma forma mais pythonica
#collections.namedtuple

# from collections import namedtuple

# Carta = namedtuple('Carta', ['valor', 'naipe'],
#                    defaults= ['VALOR', 'NAIPE']
#                    )
# as_espada = Carta('A', )
# print(as_espada._asdict()) #se nao tem metodo, pode utilizar uma namedtuple para isso
# #se eu quiser que cada campo dessa tupla tenha um nome, se utilize namedtuple
# print(as_espada)
# print(as_espada.naipe)
# print(as_espada.valor)

# # print(as_espada._field_defaults)
# for valor in as_espada:
#     print(valor)
#     print(as_espada._fields)

# from typing import NamedTuple

# #herda de namedtuple
# class Carta(NamedTuple):
#     valor: str = 'VALOR'
#     naipe: str = 'NAIPE'

#as outras coisas funcionariam da mesma forma
#a segunda maneira, teoricamente seria melhor, pq permite usar tipagem, etc

