# UNAD - Universidad Nacional Abierta y a Distancia
# | Fundamentos de Programación (213022) | Fase 5 - Problema 3
# Ingenieria Electrónica
# Estudiante: Cristian Jefrey Beltran Gomez
# 6 de diciembre de 2026

def calcular_pedido(stock_actual: int, stock_minimo: int) -> int:
    return max(0, stock_minimo - stock_actual)


inventario = [
    ["ART-001", "Teclado Mecánico", 4, 10],
    ["ART-002", "Mouse Inalámbrico", 15, 15],
    ["ART-003", "Monitor 24 pulgadas", 2, 6],
    ["ART-004", "Cable HDMI 2m", 5, 12],
    ["ART-005", "Disco SSD 500GB", 3, 8],
    ["ART-006", "Diadema con Micrófono", 9, 9],
]
    
print(f"{'Artículo':<24} | {'Cantidad a pedir'}")
print("-" * 43)
for codigo_articulo, nombre, actual, minimo in inventario:
    print(f"{nombre:<24} | {calcular_pedido(actual, minimo)}")