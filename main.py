print("-------------------------------------")
estudiantes = []
control = "s"

while control == "s":
    nombre = input("Ingrese Nombre: ")
    nota = float(input("Ingrese Nota: "))
    if nota > 10 or nota < 0:
       print("Ingrese notas entre 0-10")
    else:
        estudiantes.append({
         "nombre": nombre,
         "nota": nota   
        })
    
    control = input("Desea continuar S/N:").lower()

print("--------------FIN-----------------------")

saldo = 20.0
while saldo > 0:
    gasto  = float(input("Ingrese gastos:"))    
    if gasto > saldo:
        print("Saldo insuficiente", saldo)       
    else:
        saldo -= gasto
        print("Saldo Disponible:", saldo)
print("Presupuesto agotado")
print("-------------------------------------")

clave = "2026"
dato = input("ingrese dato:")
contador = 1 

while dato != clave:
    dato = input("ingrese otro:")
    contador+=1
    
print("logrado en", contador)



gastos_semana=[
3.50, 12.00, 1.25, 8.50, 15.00, 2.00
]

contador = 0 
for item in gastos_semana:
    if item > 5:
        print(item)
        contador+=1
        
if contador > 0: 
    print("existen ", contador)    
else:
    print("No existen datos")

    

mis_gastos = [] 
otro = "s"   
suma = 0;



while otro == "s":
     
    descripcion = input("Detalle:")
    categoria = input("Categoria:")
    
    print("Seleccione categoria")
    while True:
        try:
            monto = float(input("Costo:"))
            if monto <=0 :
                print ("el costo debe ser mayor a 0")
            else:                  
                break
        except ValueError:
            print("Solo números")
        
    gasto = {
        "descripcion": descripcion, 
        "categoria": categoria,
        "monto": monto
        }

    mis_gastos.append(gasto)

    otro = input("Continuar registrando: S/N")
    
    suma = monto + suma
    
# --- NUEVO BLOQUE: IMPRIMIR ORDENADO CON FOR ---
print("\n--- REPORTE DE GASTOS DEL DÍA ---")
for item in mis_gastos:
    print("-", item["descripcion"], item["categoria"],"$", item["monto"])

print("Total gastado: $", suma)


