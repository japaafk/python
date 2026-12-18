import timeit

def quickSort(array):
    if len(array) < 2:
        return array
    else:
        pivo = array[0]
        # LIST COMPREHENSION
        menores = [numero for numero in array[1:] if numero <= pivo]
        maiores = [numero for numero in array[1:] if numero > pivo]
        return quickSort(menores) + [pivo] + quickSort(maiores)

lista = [12, 43, 22, 91, 55, 3]
print(quickSort(lista))

tempo = timeit.timeit(lambda: quickSort(lista), number=10_000)
print(f"Tempo total: {tempo:.4f} s")
print(f"Média por execução: {tempo / 10_000:.8f} s")