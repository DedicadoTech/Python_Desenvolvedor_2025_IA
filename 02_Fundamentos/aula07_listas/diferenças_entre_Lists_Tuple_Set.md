# Diferenças entre as listas, tuplas e **sets**
## Listas [ ]
São coleções mutáveis e ordenadas que permitem elementos duplicados.

```python
pythonfrutas = ["maçã", "banana", "laranja", "maçã"]
frutas[0] = "uva"  # Pode modificar
frutas.append("melão")  # Pode adicionar
print(frutas[1])  # Acessa por índice
```
Quando usar: Quando você precisa manter a ordem, modificar elementos ou ter duplicatas.
## Tuplas ( )
São coleções imutáveis e ordenadas que permitem elementos duplicados.
```python
pythoncoordenadas = (10, 20, 30)
# coordenadas[0] = 15  # Erro! Não pode modificar
print(coordenadas[1])  # Acessa por índice
```
Quando usar: Para dados que não devem mudar (como coordenadas, configurações) ou como chaves de dicionários.
## Sets { }
São coleções mutáveis, não ordenadas e sem elementos duplicados.
```python
pythonnumeros = {1, 2, 3, 2, 1}
print(numeros)  # {1, 2, 3} - remove duplicatas automaticamente
numeros.add(4)  # Pode adicionar
# numeros[0]  # Erro! Não tem índice
```
Quando usar: Para eliminar duplicatas, testar pertencimento rapidamente ou fazer operações matemáticas (união, interseção).

|  Carácteristicas  | Lista | Tupla  | Set |
|:-----------------:|:------|:------:|----:|
|      Mutável      |✅|   ❌    |   ✅ |
|     Ordenada      |✅|   ✅    |   ❌ |
|    Duplicatas     |✅|   ✅    |   ❌ |
|      Sintaxe      |[ ]|  ( )   | { } |
| Acesso por índice |✅|     ✅  |❌|

Dica de performance: Sets são muito mais rápidos para verificar se um elemento existe (x in conjunto) do que listas!