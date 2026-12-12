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
| Nombre del compañero 1 | usuario1 | Descripción de la mejora 1 | [Ver commit](PEGAR_ENLACE_AQUI_1) |
| Nombre del compañero 2 | usuario2 | Descripción de la mejora 2 | [Ver commit](PEGAR_ENLACE_AQUI_2) |
| Nombre del compañero 3 | usuario3 | Descripción de la mejora 3 | [Ver commit](PEGAR_ENLACE_AQUI_3) |

