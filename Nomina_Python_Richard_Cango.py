###Actrividad Integradora 1###
# --- DATOS DEL EMPLEADO ---
# VALIDACION QUE EL NOMBRE DEL EMPLEADO SEA SOLO TEXTO
while True:
    nombre = input("Ingrese el Nombre del empleado: ").strip().title()
    if nombre.replace(" ", "").isalpha():
        break
    else:
         print("El nombre solo debe contener letras. Intente nuevamente.")

cedula = input("Ingrese el número de cédula sin guion: ").strip()

# --- VALIDACIÓN DE CÉDULA ---
valida = False
if len(cedula) == 10 and cedula.isdigit():
    prov = int(cedula[0:2])
    if (1 <= prov <= 24 or prov == 30) and int(cedula[2]) < 6:
        coef = [2, 1, 2, 1, 2, 1, 2, 1, 2]
        suma = 0
        for i in range(9):
            p = int(cedula[i]) * coef[i]
            suma += p - 9 if p > 9 else p
        residuo = suma % 10
        verificador = 0 if residuo == 0 else 10 - residuo
        if verificador == int(cedula[9]):
            valida = True

if not valida:
    print("Cédula inválida.")
    input("Presiona Enter para salir...")
    exit()
else:
    print("Cédula válida")

# VALIDACION QUE EL CARGO DEL EMPLEADO SEA SOLO TEXTO
while True:
    cargo = input("Ingrese el Cargo del empleado: ").strip().title()
    if cargo.replace(" ", "").isalpha():
        break
    else:
         print("El cargo solo debe contener letras. Intente nuevamente.")


# --- VALIDACIÓN DE NÚMEROS ---
while True:
    try:
        sueldo_base = float(input("Sueldo base (USD): "))
        horas_extra = int(input("Horas extra (0 a 60): "))
        bono = float(input("Bono adicional (USD): "))
        anticipos = float(input("Anticipos (USD): "))

        if sueldo_base <= 0:
            print("El sueldo base debe ser mayor a 0.")
            continue
        if horas_extra < 0 or horas_extra > 60:
            print("Las horas extra deben estar entre 0 y 60.")
            continue
        if bono < 0 or anticipos < 0:
            print("Bono y anticipos no pueden ser negativos.")
            continue

        # --- CÁLCULOS ---
        valor_hora = sueldo_base / 240
        pago_extras = horas_extra * valor_hora * 1.5
        total_ingresos = sueldo_base + pago_extras + bono

        if anticipos > total_ingresos:
            print("Los anticipos no pueden superar el total de ingresos.")
            continue
        break
    except ValueError:
        print("Error: ingrese solo números válidos.")

aporte_iess = total_ingresos * 0.0945
total_descuentos = aporte_iess + anticipos
sueldo_neto = total_ingresos - total_descuentos
# Mejora: calculo referencial del fondo de reserva (8.33%)
fondo_reserva = total_ingresos * 0.0833
# --- CLASIFICACIÓN ---
if sueldo_neto < 500:
    rango = "Rango bajo"
elif sueldo_neto <= 1000:
    rango = "Rango medio"
else:
    rango = "Rango alto"

# --- RECIBO Y GUARDADO ---
recibo = f"""
--- RECIBO DE PAGO ---
Nombre: {nombre}
Cédula: {cedula}
Cargo: {cargo}
Sueldo base: $ {sueldo_base:.2f}
Horas extra: $ {pago_extras:.2f}
Bono: $ {bono:.2f}
Total ingresos: $ {total_ingresos:.2f}
Aporte IESS (9.45%): $ {aporte_iess:.2f}
Anticipos: $ {anticipos:.2f}
Total descuentos: $ {total_descuentos:.2f}
Sueldo neto: $ {sueldo_neto:.2f}
Rango: {rango}
Fondo de reserva (ref.): $ {fondo_reserva:.2f}
"""

print(recibo)

with open("recibos.txt", "a", encoding="utf-8") as archivo:
    archivo.write(recibo + "\n")

print("Recibo guardado en recibos.txt")
input("Presiona Enter para salir...")
