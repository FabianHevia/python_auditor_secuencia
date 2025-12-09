'''

Valida que nunca haya saldo negativo en la serie.

'''

# Movimientos de ejemplo
movs = [+5000, -2000, -4000, +3000, -1000]

# Saldo de 0
saldo = 0

# Lista de problemas encontrados
problemas = []

for i, m in enumerate(movs, 1):
    # Por cada indice en movimientos hacer
    # Igualar al saldo sumado el monto del movimiento
    saldo += m
    # Si el saldo es menor que cero
    if saldo < 0:
        # Se añade a la lista de problemas encontrados (el indice y su saldo)
        problemas.append((i, saldo))

print("Eventos críticos:", problemas)
