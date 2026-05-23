# =============================================================================
# CURSO: Fundamentos de Programación (213022)
# FASE 5: Evaluación Final POA
# ESTUDIANTE: Oscar Fernando Hincapié Hernández
# PROGRAMA: Ingeniería de Sistemas
# UNIVERSIDAD: Universidad Nacional Abierta y a Distancia (UNAD)
# PROBLEMA SELECCIONADO: Problema 3 - Auditoría de Inventario
# =============================================================================

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Módulo (función) que determina la cantidad exacta a pedir para un artículo.
    Lógica de negocio:
    - Si Stock Actual < Stock Mínimo: cantidad = Mínimo Requerido - Stock Actual.
    - Si Stock Actual >= Stock Mínimo: cantidad = 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def generar_informe_pedidos(inventario):
    """
    Procesa la matriz de inventario, invoca la lógica de negocio 
     y genera la lista de pedidos requerida.
    """
    print("\n" + "="*55)
    print("   INFORME DE AUDITORÍA Y REPOSICION DE INVENTARIOS   ")
    print("="*55)
    print(f"{'Artículo / Producto':<25} | {'Cantidad a Pedir':<20}")
    print("-"*55)
    
    hubo_pedidos = False
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Llamada al módulo de lógica de negocio
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        # Formateo de la salida según el requerimiento
        print(f"{nombre:<25} | {cantidad_pedir:<20}")
        
        if cantidad_pedir > 0:
            hubo_pedidos = True
            
    print("="*55)
    if not hubo_pedidos:
        print(" NOTA: Todos los artículos cuentan con stock suficiente.")
        print("="*55)

def main():
    """
    Componente principal del programa. 
    Inicializa la matriz de datos y coordina la ejecución.
    """
    print("Sistema de Auditoría de Inventarios - Inicializando...")
    
    # Matriz inicial con 5 artículos (Estructura: [Código, Nombre, Stock Actual, Stock Mínimo])
    # Se incluyen diversos casos para probar ambos flujos de la lógica de negocio.
    matriz_inventario = [
        ["ART001", "Teclados", 12, 15],  # Necesita reabastecer (15 - 12 = 3)
        ["ART002", "Mouse Óptico", 25, 20],       # Stock suficiente (0)
        ["ART003", "Monitor 22 Pulgadas", 4, 8],  # Necesita reabastecer (8 - 4 = 4)
        ["ART004", "Impresoras", 6, 6],  # Stock exacto / suficiente (0)
        ["ART005", "Memorias USB", 8, 20]        # Necesita reabastecer (20 - 8 = 12)
    ]
    
    try:
        # Ejecución del reporte
        generar_informe_pedidos(matriz_inventario)
    except Exception as e:
        print(f"Ocurrió un error inesperado durante la ejecución: {e}")

if __name__ == "__main__":
    main()