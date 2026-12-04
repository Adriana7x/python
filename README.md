Markdown
# Control de Gastos Personales

Aplicación de consola en Python para registrar gastos diarios, almacenarlos de forma persistente y generar reportes mensuales desglosados por categoría.

## Alcance del MVP (Versión 1.0)

* **Registro diario:** Ingreso de gastos con validación de datos (montos positivos, categorías válidas y formato de fecha estándar).
* **Persistencia local:** Guardado automático en formato JSON (`data/gastos.json`) para conservar la información entre sesiones.
* **Gestión (CRUD básico):** Listado de movimientos registrados y eliminación por identificador único (`id`).
* **Reporte mensual:** Cálculo del gasto total de un mes específico (`YYYY-MM`) y subtotal por categoría.

## Modelo de Datos

Cada gasto se almacena como un diccionario dentro de una lista con la siguiente estructura:

```json
{
  "id": 1,
  "fecha": "2026-12-04",
  "categoria": "Alimentación",
  "descripcion": "Almuerzo ejecutivo",
  "monto": 5.50
}
