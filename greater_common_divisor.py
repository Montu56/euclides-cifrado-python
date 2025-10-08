# Pedir dos números
x = int(input("Escribe el valor de x: "))
y = int(input("Escribe el valor de y: "))

# Determinar mayor y menor
mayor = max(x, y)
menor = min(x, y)

# División entera
cociente = mayor // menor
residuo = mayor % menor

# Verificación: cociente * divisor + residuo
resultado = cociente * menor + residuo

# Mostrar el proceso
print(f"\nDivisión: {mayor} ÷ {menor}")
print(f"Cociente = {cociente}")
print(f"Residuo = {residuo}")
print(f"Ecuación: {cociente} * {menor} + {residuo} = {resultado}")
