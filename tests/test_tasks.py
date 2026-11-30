import unittest
from tasks import agregar_tarea, completar_tarea, pendientes


class TestTasks(unittest.TestCase):
    def test_agregar_tarea(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Leer documentación")
        self.assertEqual(tarea["titulo"], "Leer documentación")
        self.assertFalse(tarea["completada"])

    def test_completar_tarea(self):
        tareas = []
        agregar_tarea(tareas, "Practicar")
        completar_tarea(tareas, 1)
        self.assertEqual(pendientes(tareas), [])

    def test_agregar_tarea_con_categoria(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Leer documentación", "  Estudio  ")
        self.assertEqual(tarea["categoria"], "Estudio")

    def test_agregar_tarea_con_categoria_vacia(self):
        for categoria in ("", "   "):
            with self.subTest(categoria=categoria):
                with self.assertRaises(ValueError):
                    agregar_tarea([], "Leer documentación", categoria)

    def test_filtrar_pendientes_por_categoria(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        agregar_tarea(tareas, "Preparar laboratorio", "Laboratorio")
        agregar_tarea(tareas, "Repasar", "ESTUDIO")
        self.assertEqual(
            [tarea["titulo"] for tarea in pendientes(tareas, " estudio ")],
            ["Leer documentación", "Repasar"],
        )

    def test_filtrar_pendientes_por_categoria_inexistente(self):
        tareas = []
        agregar_tarea(tareas, "Leer documentación", "Estudio")
        self.assertEqual(pendientes(tareas, "Laboratorio"), [])

    def test_pendientes_sin_categoria_mantiene_compatibilidad(self):
        tareas = []
        agregar_tarea(tareas, "Estudiar")
        agregar_tarea(tareas, "Practicar")
        completar_tarea(tareas, 1)
        self.assertEqual([tarea["titulo"] for tarea in pendientes(tareas)], ["Practicar"])


if __name__ == "__main__":
    unittest.main()