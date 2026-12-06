# Fase 5 – Evaluación Final POA (Fundamentos de Programación – UNAD)

**Estudiante:** Adrián David Cujia Pérez · **Grupo:** 213022_70

## Problema 3: Reabastecimiento de inventario
Una matriz guarda el inventario con el formato `[Código, Nombre, Stock actual, Stock mínimo]`.
El programa calcula cuántas unidades hay que pedir de cada artículo:

- Si `stock actual < stock mínimo` → pedir `stock mínimo - stock actual`
- En otro caso → pedir `0`

## Cómo ejecutarlo
```bash
python inventario.py
```

## Estructuras usadas
Matriz (lista de listas), ciclo `for`, condicional `if/else`, una función con retorno (`calcular_cantidad_a_pedir`) y un procedimiento (`mostrar_informe`).
