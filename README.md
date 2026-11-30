# Sistema Integrado: Misión Órbita

Simulador de consola en Python para la planificación, autorización, ejecución y evaluación de misiones de exploración espacial. Desarrollado como entrega final del curso **SOFT-01 Principios de Programación 1** (Sección SCP0) en la Universidad CENFOTEC.

## Integrantes

* **Sharon Ávila Matute**
* **Marcela Otárola Montoya**
* **Miguel Ángel Vargas Cedeño**

**Docente:** Darío Josué Rodríguez Obando  
**Periodo:** C3-2026

---

## Descripción del sistema

El sistema integra en un único archivo (`mision_orbita.py`) los ocho algoritmos desarrollados a lo largo del curso mediante 28 funciones modulares, aplicando programación imperativa, estructuras de datos (tuplas, listas y diccionarios) y algoritmos propios de búsqueda lineal y ordenamiento burbuja.

### Funcionalidades principales

* **Preparación y evaluación de lanzamiento:** cálculo de recursos requeridos (ida, regreso y reserva), verificación de combustible y soporte vital, clasificación de riesgo y autorización.
* **Gestión de destinos:** consulta del catálogo (Luna, Marte y Europa) y búsqueda por nombre sin distinción de mayúsculas mediante recorrido con `while`.
* **Simulación de viaje:** avance día por día con verificación previa de recursos, advertencia de combustible de regreso y evento determinista de micrometeoritos en el día 2.
* **Exploración científica y estadísticas:** menú de actividades en el destino, registro de puntuaciones, cálculo propio de total, promedio, mayor y menor, y ordenamiento ascendente/descendente.
* **Verificación de regreso y supervivencia:** evaluación del combustible tras la exploración; si la tripulación queda varada, calcula los días estimados de supervivencia y detecta el recurso crítico (incluyendo empates).
* **Bitácora y resultado final:** historial cronológico numerado de eventos y clasificación oficial del estado final (*Misión exitosa*, *Misión parcialmente exitosa*, *Misión sin exploración* o *Misión fallida*).

---

## Estructura del repositorio

```text
PROYECTO--PREPARACI-N-DE-LA-MISI-N/
├── README.md
├── avance1/                 # Ejercicios 1 a 4
├── avance2/                 # Ejercicios 5 a 8
├── final/
│   └── mision_orbita.py     # Sistema integrado final
└── documentacion/
    ├── avance1/             # Documentación del Avance 1
    ├── avance2/             # Documentación del Avance 2
    └── final/               # PDF final, diagramas editables (.drawio) y exportados (.png)
```

---

## Requisitos

* **Python 3.10 o superior** (requerido para el uso de la estructura `match-case`).
* **Visual Studio Code** o cualquier terminal de sistema operativo.
* No requiere instalación de librerías externas.

---

## Instrucciones de ejecución

1. Clonar el repositorio o descargar los archivos del proyecto:
   ```bash
   git clone [https://github.com/MiguelVC95/PROYECTO--PREPARACI-N-DE-LA-MISI-N.git](https://github.com/MiguelVC95/PROYECTO--PREPARACI-N-DE-LA-MISI-N.git)
   ```

2. Navegar a la carpeta de la entrega final:
   ```bash
   cd PROYECTO--PREPARACI-N-DE-LA-MISI-N/final
   ```

3. Ejecutar el programa desde la consola:
   ```bash
   python mision_orbita.py
   ```
   *(En macOS o Linux, utilizar `python3 mision_orbita.py` si corresponde).*

4. Interactuar con el menú principal seleccionando una opción del `1` al `11`. Para iniciar un ciclo completo de misión, seleccione primero la opción **1. Preparar una nueva misión**.

---

## Restricciones técnicas aplicadas

* Uso exclusivo de consola y conceptos del paradigma imperativo vistos en clase.
* Cero variables globales modificables (solo constantes globales en `MAYÚSCULAS`).
* Algoritmos propios con ciclos para búsqueda de destinos, estadísticas (sin `sum()`, `min()`, `max()`) y ordenamiento de puntuaciones (sin `sort()`, `sorted()`).
* Sin uso de POO, archivos externos, JSON, bases de datos ni bibliotecas de terceros.
