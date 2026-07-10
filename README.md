# SplitApp

SplitApp es una aplicacion de consola en Python para dividir gastos grupales.

El objetivo de esta primera version es practicar organizacion de codigo, funciones,
entrada de datos por consola y calculos basicos con dinero.

## Estructura inicial

```text
SplitApp/
├── main.py
├── expense_splitter.py
├── README.md
└── .gitignore
```

- `main.py`: contiene la interaccion con la persona usuaria desde la consola.
- `expense_splitter.py`: contiene la logica principal para calcular balances y pagos.
- `README.md`: explica como ejecutar el proyecto y que se puede mejorar.

Separar la consola de la logica ayuda a reutilizar `expense_splitter.py` en una
futura aplicacion web con Flask o Django.

## Como ejecutar el proyecto

Necesitas tener Python instalado. Desde la carpeta del proyecto, ejecuta:

```bash
python main.py
```

Luego ingresa:

1. El numero de integrantes del grupo.
2. El nombre de cada integrante.
3. Cuanto pago cada persona.

La aplicacion mostrara:

- Total gastado.
- Aporte equitativo por persona.
- Quien pago de mas o de menos.
- Pagos sugeridos para equilibrar el grupo.

## Ejemplo

Si Ana pago 300, Luis pago 100 y Maya pago 200:

```text
Total gastado: $600.00
Aporte equitativo por persona: $200.00

Pagos sugeridos:
- Luis debe pagarle $100.00 a Ana
```

## Tareas para practicar

Antes de buscar una solucion completa, intenta implementar estas mejoras por tu cuenta:

1. Validar que no haya nombres repetidos.
2. Permitir escribir montos con coma, por ejemplo `125,50`.
3. Agregar pruebas unitarias para `split_expenses`.
4. Guardar el resumen en un archivo `.txt`.
5. Permitir repetir el calculo sin cerrar el programa.

Pista para empezar con pruebas: crea un archivo `test_expense_splitter.py` y prueba
primero un caso pequeno con tres personas.

## Ideas futuras para LinkedIn

- Agregar pruebas automatizadas con `pytest`.
- Crear una interfaz web con Flask.
- Guardar grupos y gastos en SQLite.
- Permitir multiples gastos por persona en vez de un solo total.
- Exportar el resultado a PDF o CSV.
- Agregar capturas de pantalla y una seccion de aprendizajes en el README.
- Publicar el proyecto en GitHub con commits claros y una descripcion del problema.

## Git sugerido

Primer commit recomendado:

```bash
git add main.py expense_splitter.py README.md .gitignore
git commit -m "Add basic expense splitter console app"
```
