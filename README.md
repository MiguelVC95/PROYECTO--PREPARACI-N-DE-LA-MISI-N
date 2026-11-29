# Misión Órbita

Proyecto final de **SOFT-01 Principios de Programación 1** — Universidad CENFOTEC.

**Profesor:** Dario Josué Rodríguez Obando  
**Fecha de entrega:** 30 de noviembre de 2026

## Integrantes

- Sharon Ávila Matute
- Marcela Otarola Montoya
- Miguel Angel Vargas Cedeño

## Descripción del proyecto

Misión Órbita es un sistema interactivo de consola desarrollado en Python que simula la planificación y ejecución de una misión espacial. Integra los ocho algoritmos de los avances anteriores mediante 28 funciones, incluyendo la función principal `ejecutarSistema()`.

El programa administra los recursos de la nave, evalúa las condiciones de lanzamiento, simula el viaje y la exploración científica, verifica la posibilidad de regreso y determina el resultado final de la misión. Durante el viaje se contempla un evento de micrometeoritos que afecta el combustible y el oxígeno.

## Requisitos y ejecución

- Python 3.10 o superior (por el uso de `match` y `case`).
- Una terminal o un editor como Visual Studio Code.

Clonar el repositorio:

```bash
git clone https://github.com/MiguelVC95/PROYECTO--PREPARACI-N-DE-LA-MISI-N.git
cd PROYECTO--PREPARACI-N-DE-LA-MISI-N
```

Seleccionar la rama correspondiente a la entrega final. Desde la carpeta que contiene `mision_orbita.py`, ejecutar:

```bash
python mision_orbita_001.py
```

Si el comando anterior no está disponible, utilizar `py mision_orbita.py` en Windows o `python3 mision_orbita.py` en Linux o macOS.

## Funcionalidades

| Opción | Funcionalidad |
| --- | --- |
| 1 | Preparar una nueva misión |
| 2 | Consultar estado de la misión |
| 3 | Evaluar condiciones de lanzamiento |
| 4 | Iniciar viaje |
| 5 | Realizar exploración |
| 6 | Verificar condiciones para el regreso |
| 7 | Consultar bitácora |
| 8 | Consultar y buscar destinos |
| 9 | Consultar resultados científicos y estadísticas |
| 10 | Consultar resultados finales de la misión |
| 11 | Finalizar programa |

### Destinos disponibles

| Destino | Ida (días) | Regreso (días) | Valor científico |
| --- | ---: | ---: | ---: |
| Luna | 3 | 3 | 30 |
| Marte | 5 | 5 | 60 |
| Europa | 7 | 7 | 90 |

## Ejemplo de ejecución

Para reproducir una misión exitosa, seleccionar la opción 1 e ingresar los siguientes datos:

| Dato | Valor |
| --- | --- |
| Nombre | Selene |
| Tripulantes | 2 |
| Destino | 1 (Luna) |
| Combustible | 100 |
| Oxígeno | 60 |
| Energía | 80 |
| Provisiones | 30 |

Seleccionar las opciones 3 y 4 para autorizar el lanzamiento e iniciar el viaje. Después, seleccionar la opción 5 y realizar las actividades 1, 3 y 2 del menú de exploración. Seleccionar 4 para finalizar la exploración y, desde el menú principal, seleccionar 10 para consultar el resultado final.

Resultado esperado: misión exitosa, 38 puntos científicos, una muestra recolectada y regreso posible.

## Organización del código

El sistema utiliza programación modular, parámetros, valores de retorno, estructuras condicionales, ciclos y validación de entradas.

- **Tuplas:** información fija de los destinos.
- **Diccionarios:** catálogo de destinos y estado de la misión, recursos y resultados.
- **Listas:** bitácora y registro de puntuaciones científicas.

La función `ejecutarSistema()` coordina el menú principal y controla las operaciones permitidas según el estado de la misión. El programa utiliza constantes y evita variables globales modificables.

## Casos de prueba

Se documentaron 37 casos de prueba manuales aprobados (CP-01 a CP-37), con resultados esperados, resultados obtenidos y evidencias de ejecución. Las pruebas abarcan validación de entradas, restricciones de operación, autorización y rechazo del lanzamiento, simulación del viaje, exploración, búsqueda de destinos, estadísticas, ordenamiento ascendente y descendente, condiciones de regreso y cálculo de supervivencia, incluyendo empates entre recursos críticos.

Se comprobaron los cuatro estados finales: misión exitosa, misión parcialmente exitosa, misión sin exploración y misión fallida.

## Documentación y entregables

- `mision_orbita.py`: código fuente integrado.
- Documentación final en PDF: descripción del sistema, tablas generales y de variables, diagramas de flujo, casos de prueba y evidencias.
- 28 diagramas de flujo en formato editable Draw.io (`.drawio`) y sus 28 imágenes (`.png`).
- Avances 1 y 2 del proyecto.

## Repositorio

[Repositorio del proyecto Misión Órbita](https://github.com/MiguelVC95/PROYECTO--PREPARACI-N-DE-LA-MISI-N)

Proyecto desarrollado con fines académicos.
