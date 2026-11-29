# Nombre del estudiante: Carlos Jose Anaya Reyes
# Grupo: 213022_347
# Programa: Ingenieria en IA y Ciencia de Datos
# Código Fuente: autoría propia

menu = [
    ["Biangbiang Noodles", "Fideos", 25.0],
    ["Dumplings (Jiaozi)", "Fideos", 18.0],
    ["Baozi (Steamed Buns)", "Fideos", 10.0],
    ["Chicken Hearts", "Carnes", 15.0],
    ["Duck Neck", "Carnes", 30.0],
    ["Milk Tea", "Bebidas", 12.0],
    ["Fruit Tea", "Bebidas", 15.0],
    ["Jelly Dessert", "Postres", 8.0]
]

# 2. Configuración de la promoción
categoria_objetivo = "Bebidas"
umbral = 10.0
descuento = 0.15

# 3. Encabezado de la tabla en consola
print("=" * 75)
print(f" MENÚ DEL RESTAURANTE - PROMOCIÓN DEL 15% EN {categoria_objetivo.upper()}")
print(f" Condición: Precio base mayor a {umbral} Yuanes")
print("=" * 75)
# Formato de columnas: Nombre (20), Categoría (12), Precio Base (12), Precio Final (12)
print(f"{'Producto':<22} | {'Categoría':<10} | {'Precio Base':<12} | {'Precio Final':<12}")
print("-" * 75)

# 4. Recorrer la matriz
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # 5. Lógica de negocio (condiciones con AND)
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
        # Agregamos un asterisco para que el usuario sepa dónde se aplicó el descuento
        nombre = nombre + " *" 
    else:
        precio_final = precio_base

    # 6. Mostrar resultados de forma ordenada usando formato (:.2f para 2 decimales)
    # El símbolo ￥ se usa para el Yuan chino
    print(f"{nombre:<22} | {categoria:<10} | ￥{precio_base:<11.2f} | ￥{precio_final:<11.2f}")

print("=" * 75)
print("* Este producto recibió un 15% de descuento.")
