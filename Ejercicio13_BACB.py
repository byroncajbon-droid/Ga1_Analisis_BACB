#Salario con Bono e Impuesto
#BACB
Salario_Base = 3500.00
Bono_Productividad = 500.00
Impuesto = 0.12

#Datos del Empleado
#BACB
Nombre = "Byron Bolaj"
es_empleado_fijo = True

#Calculos
#BACB
Salario_Bruto = Salario_Base + Bono_Productividad
Descuento = Salario_Bruto * Impuesto
Salario_Neto = Salario_Bruto - Descuento

#Mostrar valores
#BACB
print("Nombre del empleado: ", Nombre)
print("¿Empleado fijo?: ", es_empleado_fijo)
print("Salario Base: ", Salario_Base)
print("Bono de Productividad: ", Bono_Productividad)
print("Salario Bruto: ", Salario_Bruto)
print("Descuento por Impuesto: ", Descuento)
print("Salario Neto: ", Salario_Neto)