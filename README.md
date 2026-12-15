# Sistema de Nómina en Python

Autor: Richard Cango

Asignatura: Programación I – Universidad Ecotec

Carrera: Ingeniería en Redes Inteligentes y Ciberseguridad

## Descripción

Programa de consola en Python que calcula los ingresos totales, descuentos totales y el sueldo neto a recibir del empleado. Para el cálculo el usuario debe ingresar los datos personales y datos contables. El programa verifica que la cédula ecuatoriana sea válida, al igual que los datos ingresados sean del tipo correcto, generando un recibo ordenado y guardándolo automáticamente en un archivo de texto.

## Funcionalidades

- Ingreso de datos: nombre, cédula, cargo, sueldo base, horas extra, bono y anticipos.
- Validación de texto: asegura que el nombre y el cargo contengan únicamente letras y formato adecuado.
- Validación de cédula ecuatoriana (longitud, código de provincia, tercer dígito y dígito verificador) con mensaje de confirmación.
- Cálculo de horas extra con recargo del 50 %, total de ingresos, aporte personal al IESS (9,45 %), descuentos y sueldo neto.
- Validaciones con condicionales y `try/except`: el programa no se cierra si se ingresan datos incorrectos o fuera de rango.
- Clasificación automática por rango salarial y exportación del recibo en `recibos.txt`.

## Requisitos

- Python 3.10 o superior.

## Cómo ejecutar

```bash
# Windows
py Nomina_Python_Richard_Cango.py

# macOS y Linux
python3 Nomina_Python_Richard_Cango.py
```

## Ejemplo de recibo

![Recibo generado](captura_recibo.png)

## Mejoras de colaboradores

| Colaborador | Usuario de GitHub | Mejora realizada | Commit |
| :--- | :--- | :--- | :--- |
| Dario Francisco Ibañez Velastegui | @darioibanez | Agrega validación de texto en nombre y cargo para permitir solo letras | [Ver commit](https://github.com/richardcango15-cloud/Programacion-1/commit/ee4798192bbb07b58e7151023d92405ffe23c72c) |
| ricampoverde-cmd | @ricampoverde-cmd | Agrega cálculo referencial de fondo de reserva (8.33%) en el recibo | [Ver commit](https://github.com/richardcango15-cloud/Programacion-1/commit/3f3a6d95b84b6f8d7530b61c221cb4af10ded0e6) |
| Por asignar | - | Pendiente | - |




