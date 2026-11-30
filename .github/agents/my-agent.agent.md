## Objetivo
Agregar una categoría obligatoria a cada tarea y permitir filtrar las tareas pendientes por categoría sin alterar el comportamiento base existente[cite: 3].

## Alcance
Modificar únicamente los siguientes archivos del repositorio[cite: 3]:
- `tasks.py`
- `app.py`
- `tests/test_tasks.py`

## Restricciones Técnicas
- **Cero dependencias externas:** Utilizar exclusivamente la biblioteca estándar de Python[cite: 3].
- **Preservación de API:** No eliminar ni renombrar las funciones existentes (`agregar_tarea`, `completar_tarea`, `pendientes`)[cite: 3].
- **Retrocompatibilidad:** Mantener compatibilidad total con la firma y las pruebas actuales (si no se envía categoría o si se consulta `pendientes(tareas)` sin filtro, debe seguir funcionando)[cite: 3].
- **Alcance estricto:** No crear archivos adicionales ni realizar refactorizaciones cosméticas fuera de los archivos indicados en el alcance[cite: 3, 4].

## Especificaciones Funcionales y Criterios de Aceptación

### 1. `tasks.py`
- **`agregar_tarea(tareas, titulo, categoria="General")` (o parámetro compatible):**
  - Debe aceptar una categoría para la tarea (si se pasa explícitamente, debe ser una cadena no vacía tras aplicar `.strip()`; si es vacía o solo espacios, lanzar `ValueError`)[cite: 3, 5].
  - El diccionario de la tarea creada debe incluir la clave `"categoria"` con el valor limpio (`.strip()`)[cite: 2, 3].
  - Para mantener compatibilidad con llamadas existentes de 2 argumentos (`agregar_tarea(tareas, titulo)`), asignar un valor por defecto válido (ej. `"General"`)[cite: 3].
- **`pendientes(tareas, categoria=None)`:**
  - Debe aceptar opcionalmente un parámetro `categoria`[cite: 3].
  - Si `categoria` es `None`, devuelve todas las tareas con `"completada": False` (comportamiento actual)[cite: 2, 3].
  - Si se proporciona `categoria`, devuelve únicamente las tareas pendientes cuya categoría coincida, **sin distinguir entre mayúsculas y minúsculas** (case-insensitive, ej. `"Trabajo"` == `"trabajo"`) y tolerando espacios alrededor[cite: 3].
  - Si se filtra por una categoría inexistente, debe devolver una lista vacía `[]`.

### 2. `app.py`
- Actualizar los ejemplos de llamadas a `agregar_tarea` incluyendo categorías (ej. `"Estudio"`, `"Laboratorio"`)[cite: 2, 3].
- Mostrar la categoría al imprimir las tareas pendientes y demostrar brevemente el filtrado por categoría[cite: 2, 3].

### 3. `tests/test_tasks.py`
Mantener los tests existentes intactos y agregar pruebas unitarias con `unittest` que cubran[cite: 2, 3]:
1. Creación exitosa de tarea con categoría válida (verificando que se guarda correctamente)[cite: 3].
2. Validación de error (`ValueError`) al intentar agregar una tarea con categoría vacía (`""`) o compuesta solo por espacios en blanco (`"   "`)[cite: 3, 5].
3. Filtrado de tareas pendientes por categoría (verificando coincidencia exacta e insensibilidad a mayúsculas/minúsculas)[cite: 3].
4. Filtrado por una categoría que no existe, comprobando que retorna una lista vacía `[]`.
5. Llamada a `pendientes(tareas)` sin argumento de categoría para asegurar retrocompatibilidad[cite: 3].

## Validación y Definition of Done (DoD)
Antes de abrir o dar por terminado el Pull Request, ejecutar y verificar que ambos comandos finalicen sin errores (`exit code 0`):
```bash
python app.py
python -m unittest discover -s tests
```[cite: 3]
