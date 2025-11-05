# Binary search

lista = [2, 5, 9, 11, 14, 16, 21, 24, 27, 30, 32]

found = False
search_term = 24

# first and last pointers
first = 0
last = len(lista) - 1

while not found and last >= first:
    mid = (first + last) // 2

    if search_term == lista[mid]:
        found = True
        break
    elif search_term > lista[mid]:
        first = mid + 1
    else:
        last = mid - 1

if found:
    print("Found data item")
else:
    print("Item not found")
