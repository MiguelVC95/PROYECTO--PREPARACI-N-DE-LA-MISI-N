# ==============================================================================
# Archivo:      mision_orbita.py
# Curso:        SOFT-01 Principios de Programación 1 - Sección SCP0
# Integrantes:  Sharon Ávila Matute, Marcela Otárola Montoya,
#               Miguel Ángel Vargas Cedeño
# Fecha:        26/11/2026
# Versión:      3.0 (Final)
# Descripción:  Sistema integrado Misión Órbita que administra el ciclo completo
#               de una misión de exploración espacial mediante funciones,
#               estructuras de datos (tuplas, listas y diccionarios) y
#               algoritmos propios de búsqueda y ordenamiento.
# ==============================================================================


# ==============================================================================
# RUBRO: DECLARACIÓN DE CONSTANTES GLOBALES
# Solo se permiten constantes globales (en MAYÚSCULAS con guion bajo).
# No se utilizan variables globales modificables ni números mágicos en fórmulas.
# ==============================================================================
CONSUMO_COMBUSTIBLE_DIA = 8
CONSUMO_OXIGENO_TRIPULANTE_DIA = 2
CONSUMO_ENERGIA_DIA = 5
CONSUMO_PROVISIONES_TRIPULANTE_DIA = 1

RESERVA_COMBUSTIBLE = 10
RESERVA_OXIGENO = 5
RESERVA_ENERGIA = 10
RESERVA_PROVISIONES = 3

MARGEN_MINIMO_ADVERTENCIA = 10

# Constantes del evento determinista durante el viaje
DIA_EVENTO_MICROMETEORITOS = 2
COSTO_EVENTO_COMBUSTIBLE = 12
COSTO_EVENTO_OXIGENO = 6

ENERGIA_ANALIZAR = 8
PROVISIONES_ANALIZAR = 0
PUNTOS_ANALIZAR = 10

ENERGIA_MUESTRA = 12
PROVISIONES_MUESTRA = 2
PUNTOS_MUESTRA = 20

ENERGIA_OBSERVACION = 5
PROVISIONES_OBSERVACION = 0
PUNTOS_OBSERVACION = 8

# Tupla inmutable con los nombres oficiales de los destinos (Requerimiento 7.1)
DESTINOS_NOMBRES = ("Luna", "Marte", "Europa")


# ==============================================================================
# RUBRO: FUNCIONES AUXILIARES DE ENTRADA Y CATÁLOGO DE DATOS
# ==============================================================================

def crearCatalogoDestinos():
    """
    Propósito: construye y retorna el diccionario con la información fija de
               cada destino del simulador (ida, regreso y valor científico).
    Parámetros: ninguno.
    Retorna: dict con la información de Luna, Marte y Europa.
    """
    catalogoDestinos = {
        "Luna": {
            "nombre": "Luna",
            "diasIda": 3,
            "diasRegreso": 3,
            "valorCientifico": 30
        },
        "Marte": {
            "nombre": "Marte",
            "diasIda": 5,
            "diasRegreso": 5,
            "valorCientifico": 60
        },
        "Europa": {
            "nombre": "Europa",
            "diasIda": 7,
            "diasRegreso": 7,
            "valorCientifico": 90
        }
    }
    return catalogoDestinos


def leerEnteroPositivo(mensaje, permitirCero):
    """
    Propósito: solicita al usuario un número entero por consola y valida que
               sea numérico decimal y positivo (o mayor/igual a cero según parámetro).
    Parámetros:
        mensaje (str): texto que se muestra al solicitar el dato.
        permitirCero (bool): True si acepta 0, False si exige mayor que 0.
    Retorna: int con el valor validado.
    """
    valorValido = False
    numero = 0

    # Ciclo de validación controlado por bandera booleana (sin break/continue)
    while not valorValido:
        entrada = input(mensaje).strip()
        if entrada.isdecimal():
            numero = int(entrada)
            if permitirCero or numero > 0:
                valorValido = True
            else:
                print("Error: debe ingresar un número entero mayor que cero.")
        else:
            print("Error: debe ingresar un número entero positivo válido.")

    return numero


def registrarEvento(mision, evento):
    """
    Propósito: agrega un evento cronológico a la bitácora de la misión.
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
        evento (str): descripción textual del evento ocurrido.
    Retorna: None (actualiza la lista bitacora dentro del diccionario mision).
    """
    mision["bitacora"].append(evento)


# ==============================================================================
# RUBRO: FUNCIONES DE GESTIÓN DE DESTINOS (CONSULTA, SELECCIÓN Y BÚSQUEDA)
# ==============================================================================

def consultarDestinos(destinosNombres, catalogoDestinos):
    """
    Propósito: muestra en consola todos los destinos registrados junto con su
               duración de ida, duración de regreso y valor científico.
    Parámetros:
        destinosNombres (tuple): tupla con los nombres de los destinos.
        catalogoDestinos (dict): diccionario con los datos de cada destino.
    Retorna: None.
    """
    print("\n========== DESTINOS DISPONIBLES ==========")
    indice = 0
    while indice < len(destinosNombres):
        nombre = destinosNombres[indice]
        info = catalogoDestinos[nombre]
        print(str(indice + 1) + ". " + info["nombre"]
              + " | Ida: " + str(info["diasIda"]) + " días"
              + " | Regreso: " + str(info["diasRegreso"]) + " días"
              + " | Valor científico: " + str(info["valorCientifico"]) + " puntos")
        indice = indice + 1


def buscarDestinoPorNombre(destinosNombres, catalogoDestinos, nombreBuscado):
    """
    Propósito: busca un destino por nombre mediante recorrido secuencial con
               ciclo while (sin usar el operador in ni el método index()).
    Parámetros:
        destinosNombres (tuple): tupla con los nombres de los destinos.
        catalogoDestinos (dict): diccionario con los datos de cada destino.
        nombreBuscado (str): nombre del destino ingresado por el usuario.
    Retorna: dict con la información del destino si existe, o None si no existe.
    """
    objetivo = nombreBuscado.strip().lower()
    indice = 0
    destinoEncontrado = None

    # Algoritmo de búsqueda lineal controlado por índice y resultado
    while indice < len(destinosNombres) and destinoEncontrado is None:
        nombreActual = destinosNombres[indice]
        if nombreActual.lower() == objetivo:
            destinoEncontrado = catalogoDestinos[nombreActual]
        indice = indice + 1

    return destinoEncontrado


def seleccionarDestino(destinosNombres, catalogoDestinos):
    """
    Propósito: permite al usuario elegir un destino válido desde las estructuras
               de datos sin depender de índices fijos.
    Parámetros:
        destinosNombres (tuple): tupla con los nombres de los destinos.
        catalogoDestinos (dict): diccionario con los datos de cada destino.
    Retorna: dict con la información del destino seleccionado.
    """
    consultarDestinos(destinosNombres, catalogoDestinos)
    destinoSeleccionado = None
    totalDestinos = len(destinosNombres)

    while destinoSeleccionado is None:
        opcion = leerEnteroPositivo(
            "Seleccione el destino (1 a " + str(totalDestinos) + "): ",
            False
        )
        if opcion >= 1 and opcion <= totalDestinos:
            nombreElegido = destinosNombres[opcion - 1]
            destinoSeleccionado = catalogoDestinos[nombreElegido]
        else:
            print("Opción de destino no válida. Intente nuevamente.")

    return destinoSeleccionado


# ==============================================================================
# RUBRO: FUNCIONES DE PREPARACIÓN, VERIFICACIÓN Y AUTORIZACIÓN (AVANCE 1 + 2)
# ==============================================================================

def calcularRecursosRequeridos(diasIda, diasRegreso, tripulantes):
    """
    Propósito: calcula los recursos necesarios para la misión (combustible de
               ida, regreso, reserva y total; oxígeno, energía y provisiones).
    Parámetros:
        diasIda (int): duración estimada del viaje de ida en días.
        diasRegreso (int): duración estimada del viaje de regreso en días.
        tripulantes (int): cantidad de integrantes de la tripulación.
    Retorna: dict con todos los recursos requeridos calculados.
    """
    combustibleIda = diasIda * CONSUMO_COMBUSTIBLE_DIA
    combustibleRegreso = diasRegreso * CONSUMO_COMBUSTIBLE_DIA
    combustibleTotal = combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE

    oxigenoRequerido = diasIda * tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA + RESERVA_OXIGENO
    energiaRequerida = diasIda * CONSUMO_ENERGIA_DIA + RESERVA_ENERGIA
    provisionesRequeridas = diasIda * tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA + RESERVA_PROVISIONES

    recursosRequeridos = {
        "combustibleIda": combustibleIda,
        "combustibleRegreso": combustibleRegreso,
        "combustibleTotal": combustibleTotal,
        "oxigenoRequerido": oxigenoRequerido,
        "energiaRequerida": energiaRequerida,
        "provisionesRequeridas": provisionesRequeridas
    }
    return recursosRequeridos


def verificarCombustible(combustibleDisponible, combustibleIda,
                         combustibleRegreso, combustibleTotal):
    """
    Propósito: verifica el margen adicional de combustible; muestra las seis
               salidas obligatorias y advierte si el combustible es insuficiente
               o si el margen es menor a MARGEN_MINIMO_ADVERTENCIA.
    Parámetros:
        combustibleDisponible (int): combustible actual de la nave.
        combustibleIda (int): combustible requerido para llegar.
        combustibleRegreso (int): combustible requerido para regresar.
        combustibleTotal (int): combustible total requerido (ida + regreso + reserva).
    Retorna: tupla (combustibleAdicional: int, margenBajo: bool).
    """
    combustibleAdicional = combustibleDisponible - combustibleTotal
    margenBajo = False

    print("\n--- Verificación de combustible ---")
    print("Combustible disponible: " + str(combustibleDisponible) + " unidades")
    print("Combustible requerido para llegar: " + str(combustibleIda) + " unidades")
    print("Combustible requerido para regresar: " + str(combustibleRegreso) + " unidades")
    print("Reserva de emergencia: " + str(RESERVA_COMBUSTIBLE) + " unidades")
    print("Combustible total requerido: " + str(combustibleTotal) + " unidades")
    print("Combustible adicional disponible: " + str(combustibleAdicional) + " unidades")

    if combustibleAdicional < 0:
        print("Advertencia: combustible insuficiente para cubrir ida, regreso y reserva.")
        margenBajo = True
    elif combustibleAdicional < MARGEN_MINIMO_ADVERTENCIA:
        print("Advertencia: el margen adicional de combustible es bajo.")
        margenBajo = True

    return (combustibleAdicional, margenBajo)


def verificarSoporteTripulacion(oxigenoDisponible, oxigenoRequerido,
                                provisionesDisponibles, provisionesRequeridas):
    """
    Propósito: determina mediante condicional doble si el oxígeno y las
               provisiones disponibles alcanzan para soportar a la tripulación.
    Parámetros:
        oxigenoDisponible (int): oxígeno disponible en la nave.
        oxigenoRequerido (int): oxígeno mínimo requerido.
        provisionesDisponibles (int): provisiones disponibles en la nave.
        provisionesRequeridas (int): provisiones mínimas requeridas.
    Retorna: bool (True si hay soporte suficiente, False en caso contrario).
    """
    soporteSuficiente = False

    # Condicional doble compuesta sin detallar el recurso faltante (Ejercicio 3)
    if (oxigenoDisponible >= oxigenoRequerido
            and provisionesDisponibles >= provisionesRequeridas):
        print("La nave posee recursos suficientes para la tripulación.")
        soporteSuficiente = True
    else:
        print("La nave no posee recursos suficientes para la tripulación.")

    return soporteSuficiente


def determinarNivelRiesgo(combustibleAdicional, oxigenoDisponible, oxigenoRequerido,
                          energiaDisponible, energiaRequerida,
                          provisionesDisponibles, provisionesRequeridas):
    """
    Propósito: clasifica el nivel de riesgo de la misión (Alto, Medio o Bajo)
               según la suficiencia de los recursos y el margen de combustible.
    Parámetros:
        combustibleAdicional (int): excedente de combustible tras ida, regreso y reserva.
        oxigenoDisponible (int): oxígeno disponible.
        oxigenoRequerido (int): oxígeno requerido.
        energiaDisponible (int): energía disponible.
        energiaRequerida (int): energía requerida.
        provisionesDisponibles (int): provisiones disponibles.
        provisionesRequeridas (int): provisiones requeridas.
    Retorna: str con el nivel de riesgo ("Alto", "Medio" o "Bajo").
    """
    if (combustibleAdicional < 0
            or oxigenoDisponible < oxigenoRequerido
            or energiaDisponible < energiaRequerida
            or provisionesDisponibles < provisionesRequeridas):
        nivelRiesgo = "Alto"
    elif combustibleAdicional < MARGEN_MINIMO_ADVERTENCIA:
        nivelRiesgo = "Medio"
    else:
        nivelRiesgo = "Bajo"

    return nivelRiesgo


def autorizarLanzamiento(combustibleDisponible, combustibleTotal,
                         oxigenoDisponible, oxigenoRequerido,
                         energiaDisponible, energiaRequerida,
                         provisionesDisponibles, provisionesRequeridas):
    """
    Propósito: decide mediante condicional doble sin anidación si el lanzamiento
               se autoriza exigiendo cobertura de los cuatro recursos, incluido
               el combustible de regreso y reserva.
    Parámetros:
        combustibleDisponible (int): combustible disponible.
        combustibleTotal (int): combustible total requerido (ida + regreso + reserva).
        oxigenoDisponible (int): oxígeno disponible.
        oxigenoRequerido (int): oxígeno requerido.
        energiaDisponible (int): energía disponible.
        energiaRequerida (int): energía requerida.
        provisionesDisponibles (int): provisiones disponibles.
        provisionesRequeridas (int): provisiones requeridas.
    Retorna: bool (True si se autoriza, False si se rechaza).
    """
    autorizado = False

    # Condicional doble sin anidación (Ejercicio 4)
    if (combustibleDisponible >= combustibleTotal
            and oxigenoDisponible >= oxigenoRequerido
            and energiaDisponible >= energiaRequerida
            and provisionesDisponibles >= provisionesRequeridas):
        print("Lanzamiento autorizado.")
        autorizado = True
    else:
        print("Lanzamiento no autorizado. La misión debe ser revisada.")

    return autorizado


def prepararNuevaMision(destinosNombres, catalogoDestinos):
    """
    Propósito: solicita los datos de una nueva misión, calcula sus recursos
               requeridos e inicializa el diccionario de estado y la bitácora.
    Parámetros:
        destinosNombres (tuple): tupla con los nombres de los destinos.
        catalogoDestinos (dict): diccionario con los datos de cada destino.
    Retorna: dict con el estado inicial completo de la nueva misión.
    """
    print("\n========== PREPARAR NUEVA MISIÓN ==========")
    nombreMision = ""
    while nombreMision == "":
        nombreMision = input("Ingrese el nombre de la misión: ").strip()
        if nombreMision == "":
            print("Error: el nombre de la misión no puede estar vacío.")

    tripulantes = leerEnteroPositivo("Ingrese la cantidad de tripulantes: ", False)
    destinoInfo = seleccionarDestino(destinosNombres, catalogoDestinos)

    combustibleDisponible = leerEnteroPositivo("Ingrese el combustible disponible: ", True)
    oxigenoDisponible = leerEnteroPositivo("Ingrese el oxígeno disponible: ", True)
    energiaDisponible = leerEnteroPositivo("Ingrese la energía disponible: ", True)
    provisionesDisponibles = leerEnteroPositivo("Ingrese las provisiones disponibles: ", True)

    requeridos = calcularRecursosRequeridos(
        destinoInfo["diasIda"],
        destinoInfo["diasRegreso"],
        tripulantes
    )

    # Diccionario principal que centraliza el estado de la misión (Requerimiento 7.2)
    mision = {
        "nombre": nombreMision,
        "tripulantes": tripulantes,
        "destino": destinoInfo["nombre"],
        "diasIda": destinoInfo["diasIda"],
        "diasRegreso": destinoInfo["diasRegreso"],
        "valorCientificoDestino": destinoInfo["valorCientifico"],
        "combustible": combustibleDisponible,
        "combustibleIda": requeridos["combustibleIda"],
        "combustibleRegreso": requeridos["combustibleRegreso"],
        "combustibleTotalRequerido": requeridos["combustibleTotal"],
        "oxigeno": oxigenoDisponible,
        "oxigenoRequerido": requeridos["oxigenoRequerido"],
        "energia": energiaDisponible,
        "energiaRequerida": requeridos["energiaRequerida"],
        "provisiones": provisionesDisponibles,
        "provisionesRequeridas": requeridos["provisionesRequeridas"],
        "diasTranscurridos": 0,
        "puntosCientificos": 0,
        "muestrasRecolectadas": 0,
        "actividadesRealizadas": 0,
        "margenBajo": False,
        "soporteTripulacion": False,
        "nivelRiesgo": "Sin evaluar",
        "autorizada": False,
        "enDestino": False,
        "viajeFallido": False,
        "exploracionCompletada": False,
        "regresoVerificado": False,
        "regresoPosible": False,
        "diasSupervivencia": 0,
        "recursoCritico": "No aplica",
        "estadoActual": "Preparada",
        "bitacora": [],
        "puntuaciones": []
    }

    registrarEvento(mision, "Misión creada.")

    print("\n--- Resumen de recursos requeridos ---")
    print("Misión: " + mision["nombre"])
    print("Destino: " + mision["destino"])
    print("Tripulantes: " + str(mision["tripulantes"]))
    print("Duración estimada hasta el destino: " + str(mision["diasIda"]) + " días")
    print("Combustible para llegar: " + str(mision["combustibleIda"]) + " unidades")
    print("Combustible para regresar: " + str(mision["combustibleRegreso"]) + " unidades")
    print("Reserva de combustible: " + str(RESERVA_COMBUSTIBLE) + " unidades")
    print("Combustible total requerido: " + str(mision["combustibleTotalRequerido"]) + " unidades")
    print("Oxígeno requerido: " + str(mision["oxigenoRequerido"]) + " unidades")
    print("Energía requerida: " + str(mision["energiaRequerida"]) + " unidades")
    print("Provisiones requeridas: " + str(mision["provisionesRequeridas"]) + " unidades")

    return mision


def evaluarCondicionesLanzamiento(mision):
    """
    Propósito: coordina la verificación de combustible, soporte de tripulación,
               clasificación de riesgo y autorización de lanzamiento.
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
    Retorna: bool (True si el lanzamiento fue autorizado, False si no).
    """
    print("\n========== EVALUACIÓN DE CONDICIONES DE LANZAMIENTO ==========")
    combustibleAdicional, margenBajo = verificarCombustible(
        mision["combustible"],
        mision["combustibleIda"],
        mision["combustibleRegreso"],
        mision["combustibleTotalRequerido"]
    )
    mision["margenBajo"] = margenBajo

    mision["soporteTripulacion"] = verificarSoporteTripulacion(
        mision["oxigeno"],
        mision["oxigenoRequerido"],
        mision["provisiones"],
        mision["provisionesRequeridas"]
    )

    nivelRiesgo = determinarNivelRiesgo(
        combustibleAdicional,
        mision["oxigeno"],
        mision["oxigenoRequerido"],
        mision["energia"],
        mision["energiaRequerida"],
        mision["provisiones"],
        mision["provisionesRequeridas"]
    )
    mision["nivelRiesgo"] = nivelRiesgo
    print("Nivel de riesgo estimado: " + nivelRiesgo)

    autorizado = autorizarLanzamiento(
        mision["combustible"],
        mision["combustibleTotalRequerido"],
        mision["oxigeno"],
        mision["oxigenoRequerido"],
        mision["energia"],
        mision["energiaRequerida"],
        mision["provisiones"],
        mision["provisionesRequeridas"]
    )

    mision["autorizada"] = autorizado
    if autorizado:
        mision["estadoActual"] = "Autorizada"
        registrarEvento(mision, "Lanzamiento autorizado.")
    else:
        mision["estadoActual"] = "No autorizada"
        registrarEvento(mision, "Lanzamiento no autorizado.")

    return autorizado


# ==============================================================================
# RUBRO: FUNCIONES DE SIMULACIÓN DE VIAJE Y EXPLORACIÓN (AVANCE 2 INTEGRADO)
# ==============================================================================

def aplicarEventoViaje(mision, diaActual):
    """
    Propósito: aplica un evento determinista en el día configurado del trayecto
               (desvío por micrometeoritos) descontando combustible y oxígeno
               extra sin dejar valores negativos.
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
        diaActual (int): número del día recién completado.
    Retorna: None.
    """
    if diaActual == DIA_EVENTO_MICROMETEORITOS:
        mision["combustible"] = mision["combustible"] - COSTO_EVENTO_COMBUSTIBLE
        if mision["combustible"] < 0:
            mision["combustible"] = 0

        mision["oxigeno"] = mision["oxigeno"] - COSTO_EVENTO_OXIGENO
        if mision["oxigeno"] < 0:
            mision["oxigeno"] = 0

        mensajeEvento = (
            "Evento en ruta (Día " + str(diaActual)
            + "): desvío por micrometeoritos (-" + str(COSTO_EVENTO_COMBUSTIBLE)
            + " combustible, -" + str(COSTO_EVENTO_OXIGENO) + " oxígeno)."
        )
        print("  " + mensajeEvento)
        registrarEvento(mision, mensajeEvento)


def simularViaje(mision):
    """
    Propósito: simula día a día el viaje hacia el destino verificando recursos
               antes de cada descuento, aplicando eventos deterministas y
               actualizando el estado y la bitácora.
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
    Retorna: bool (True si llegó al destino, False si el viaje se interrumpió).
    """
    print("\n========== SIMULACIÓN DEL VIAJE HACIA " + mision["destino"].upper() + " ==========")
    registrarEvento(mision, "Viaje iniciado hacia " + mision["destino"] + ".")

    consumoOxigenoDia = CONSUMO_OXIGENO_TRIPULANTE_DIA * mision["tripulantes"]
    consumoProvisionesDia = CONSUMO_PROVISIONES_TRIPULANTE_DIA * mision["tripulantes"]

    diasTranscurridos = 0
    misionActiva = True

    # Ciclo while controlado por contador de días y bandera booleana
    while diasTranscurridos < mision["diasIda"] and misionActiva:
        if (mision["combustible"] >= CONSUMO_COMBUSTIBLE_DIA
                and mision["oxigeno"] >= consumoOxigenoDia
                and mision["energia"] >= CONSUMO_ENERGIA_DIA
                and mision["provisiones"] >= consumoProvisionesDia):

            # Verificación previa: proyecta si consumir este día compromete el combustible de regreso
            combustibleTrasDia = mision["combustible"] - CONSUMO_COMBUSTIBLE_DIA
            if combustibleTrasDia < mision["combustibleRegreso"]:
                print("  Advertencia: avanzar el día " + str(diasTranscurridos + 1)
                      + " compromete el combustible de regreso.")

            mision["combustible"] = mision["combustible"] - CONSUMO_COMBUSTIBLE_DIA
            mision["oxigeno"] = mision["oxigeno"] - consumoOxigenoDia
            mision["energia"] = mision["energia"] - CONSUMO_ENERGIA_DIA
            mision["provisiones"] = mision["provisiones"] - consumoProvisionesDia

            diasTranscurridos = diasTranscurridos + 1
            mision["diasTranscurridos"] = diasTranscurridos

            registrarEvento(mision, "Día " + str(diasTranscurridos) + " completado.")
            print("Día " + str(diasTranscurridos)
                  + " | Combustible: " + str(mision["combustible"])
                  + " | Oxígeno: " + str(mision["oxigeno"])
                  + " | Energía: " + str(mision["energia"])
                  + " | Provisiones: " + str(mision["provisiones"]))

            aplicarEventoViaje(mision, diasTranscurridos)

            # Alerta preventiva si el combustible restante cae por debajo del regreso tras el evento
            if mision["combustible"] < mision["combustibleRegreso"]:
                print("  Aviso: el combustible restante (" + str(mision["combustible"])
                      + ") es menor al requerido para regresar ("
                      + str(mision["combustibleRegreso"]) + ").")
        else:
            misionActiva = False

    if diasTranscurridos == mision["diasIda"]:
        mision["enDestino"] = True
        mision["viajeFallido"] = False
        mision["estadoActual"] = "En destino"
        registrarEvento(mision, mision["destino"] + " alcanzado.")

        print("\nLa nave llegó al destino en " + str(diasTranscurridos) + " días.")
        print("Recursos restantes:")
        print("  Combustible: " + str(mision["combustible"]) + " unidades")
        print("  Oxígeno: " + str(mision["oxigeno"]) + " unidades")
        print("  Energía: " + str(mision["energia"]) + " unidades")
        print("  Provisiones: " + str(mision["provisiones"]) + " unidades")
        return True
    else:
        diaFallo = diasTranscurridos + 1
        mision["enDestino"] = False
        mision["viajeFallido"] = True
        mision["estadoActual"] = "Misión fallida"
        registrarEvento(mision, "Viaje interrumpido en el día " + str(diaFallo) + ".")

        print("\nViaje interrumpido en el día " + str(diaFallo) + ".")
        if mision["combustible"] < CONSUMO_COMBUSTIBLE_DIA:
            print("  - Combustible insuficiente: disponible " + str(mision["combustible"])
                  + " unidades, se requieren " + str(CONSUMO_COMBUSTIBLE_DIA) + " unidades")
        if mision["oxigeno"] < consumoOxigenoDia:
            print("  - Oxígeno insuficiente: disponible " + str(mision["oxigeno"])
                  + " unidades, se requieren " + str(consumoOxigenoDia) + " unidades")
        if mision["energia"] < CONSUMO_ENERGIA_DIA:
            print("  - Energía insuficiente: disponible " + str(mision["energia"])
                  + " unidades, se requieren " + str(CONSUMO_ENERGIA_DIA) + " unidades")
        if mision["provisiones"] < consumoProvisionesDia:
            print("  - Provisiones insuficientes: disponible " + str(mision["provisiones"])
                  + " unidades, se requieren " + str(consumoProvisionesDia) + " unidades")
        print("Días completados: " + str(diasTranscurridos))
        return False


def puedeRealizarAlgunaActividad(mision):
    """
    Propósito: verifica si la nave cuenta con energía y provisiones suficientes
               para ejecutar al menos una de las actividades científicas.
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
    Retorna: bool (True si puede ejecutar al menos una actividad, False si no).
    """
    puedeAnalizar = (mision["energia"] >= ENERGIA_ANALIZAR
                     and mision["provisiones"] >= PROVISIONES_ANALIZAR)
    puedeMuestra = (mision["energia"] >= ENERGIA_MUESTRA
                    and mision["provisiones"] >= PROVISIONES_MUESTRA)
    puedeObservar = (mision["energia"] >= ENERGIA_OBSERVACION
                     and mision["provisiones"] >= PROVISIONES_OBSERVACION)
    return puedeAnalizar or puedeMuestra or puedeObservar


def realizarActividad(mision, nombreActividad, costoEnergia, costoProvisiones,
                      puntos, esMuestra, textoBitacora):
    """
    Propósito: valida recursos y ejecuta una actividad científica, actualizando
               recursos, contadores, acumulador, lista de puntuaciones y bitácora.
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
        nombreActividad (str): nombre descriptivo de la actividad.
        costoEnergia (int): energía requerida.
        costoProvisiones (int): provisiones requeridas.
        puntos (int): puntos científicos otorgados.
        esMuestra (bool): True si la actividad recolecta una muestra.
        textoBitacora (str): texto a registrar en la bitácora.
    Retorna: bool (True si se realizó la actividad, False si faltaron recursos).
    """
    realizada = False
    if mision["energia"] >= costoEnergia and mision["provisiones"] >= costoProvisiones:
        mision["energia"] = mision["energia"] - costoEnergia
        mision["provisiones"] = mision["provisiones"] - costoProvisiones
        mision["actividadesRealizadas"] = mision["actividadesRealizadas"] + 1
        if esMuestra:
            mision["muestrasRecolectadas"] = mision["muestrasRecolectadas"] + 1
        mision["puntosCientificos"] = mision["puntosCientificos"] + puntos
        mision["puntuaciones"].append(puntos)
        registrarEvento(mision, textoBitacora)
        print("Actividad realizada: " + nombreActividad + ". Puntos obtenidos: " + str(puntos))
        realizada = True
    else:
        print("Recursos insuficientes para realizar '" + nombreActividad
              + "'. Elija otra actividad o finalice la exploración.")
    return realizada


def ejecutarExploracion(mision):
    """
    Propósito: ejecuta el menú repetitivo de actividades científicas en el
               destino, controla la permanencia según recursos disponibles y
               verifica automáticamente el regreso al concluir.
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
    Retorna: int con el total de puntos científicos acumulados.
    """
    print("\n========== EXPLORACIÓN CIENTÍFICA EN " + mision["destino"].upper() + " ==========")
    exploracionActiva = True

    while exploracionActiva and puedeRealizarAlgunaActividad(mision):
        print("\n--- Menú de exploración ---")
        print("Energía: " + str(mision["energia"])
              + " | Provisiones: " + str(mision["provisiones"]))
        print("1. Analizar terreno (Energía: " + str(ENERGIA_ANALIZAR)
              + ", Provisiones: " + str(PROVISIONES_ANALIZAR)
              + ", Puntos: " + str(PUNTOS_ANALIZAR) + ")")
        print("2. Recolectar muestra (Energía: " + str(ENERGIA_MUESTRA)
              + ", Provisiones: " + str(PROVISIONES_MUESTRA)
              + ", Puntos: " + str(PUNTOS_MUESTRA) + ")")
        print("3. Realizar observación (Energía: " + str(ENERGIA_OBSERVACION)
              + ", Provisiones: " + str(PROVISIONES_OBSERVACION)
              + ", Puntos: " + str(PUNTOS_OBSERVACION) + ")")
        print("4. Finalizar exploración")

        opcionMenu = leerEnteroPositivo("Seleccione una opción: ", False)

        match opcionMenu:
            case 1:
                realizarActividad(
                    mision, "Analizar terreno",
                    ENERGIA_ANALIZAR, PROVISIONES_ANALIZAR, PUNTOS_ANALIZAR,
                    False, "Terreno analizado (+" + str(PUNTOS_ANALIZAR) + " pts)."
                )
            case 2:
                realizarActividad(
                    mision, "Recolectar muestra",
                    ENERGIA_MUESTRA, PROVISIONES_MUESTRA, PUNTOS_MUESTRA,
                    True, "Muestra recolectada (+" + str(PUNTOS_MUESTRA) + " pts)."
                )
            case 3:
                realizarActividad(
                    mision, "Realizar observación",
                    ENERGIA_OBSERVACION, PROVISIONES_OBSERVACION, PUNTOS_OBSERVACION,
                    False, "Observación realizada (+" + str(PUNTOS_OBSERVACION) + " pts)."
                )
            case 4:
                exploracionActiva = False
            case _:
                print("Opción no válida.")

    if exploracionActiva and not puedeRealizarAlgunaActividad(mision):
        print("\nNo quedan recursos suficientes para realizar más actividades. La exploración finaliza.")

    mision["exploracionCompletada"] = True
    registrarEvento(mision, "Exploración finalizada.")

    print("\n--- Resumen de exploración ---")
    print("Actividades realizadas: " + str(mision["actividadesRealizadas"]))
    print("Muestras recolectadas: " + str(mision["muestrasRecolectadas"]))
    print("Puntos científicos: " + str(mision["puntosCientificos"]))
    print("Energía restante: " + str(mision["energia"]) + " unidades")
    print("Provisiones restantes: " + str(mision["provisiones"]) + " unidades")

    # Se reinicia para registrar la verificación posterior a la exploración
    mision["regresoVerificado"] = False
    # Regla 7.6: verificar automáticamente el combustible de regreso tras explorar
    verificarCombustibleRegreso(mision)

    return mision["puntosCientificos"]


# ==============================================================================
# RUBRO: VERIFICACIÓN DE REGRESO Y CÁLCULO DE SUPERVIVENCIA (SECCIÓN 7.9 Y 7.10)
# ==============================================================================

def calcularDiasSupervivencia(tripulantes, oxigeno, provisiones, energia):
    """
    Propósito: estima los días completos que sobrevive una tripulación varada
               usando división entera y condicionales (sin min() ni max()),
               identificando el recurso crítico o los empates.
    Parámetros:
        tripulantes (int): cantidad de tripulantes (mayor que 0).
        oxigeno (int): oxígeno restante.
        provisiones (int): provisiones restantes.
        energia (int): energía restante.
    Retorna: tupla (diasSupervivencia: int, recursoCritico: str).
    """
    consumoOxigenoDia = tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA
    consumoProvisionesDia = tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA

    diasOxigeno = oxigeno // consumoOxigenoDia
    diasProvisiones = provisiones // consumoProvisionesDia
    diasEnergia = energia // CONSUMO_ENERGIA_DIA

    print("Días por oxígeno: " + str(diasOxigeno))
    print("Días por provisiones: " + str(diasProvisiones))
    print("Días por energía: " + str(diasEnergia))

    # Obtención del mínimo sin usar min()
    diasSupervivencia = diasOxigeno
    if diasProvisiones < diasSupervivencia:
        diasSupervivencia = diasProvisiones
    if diasEnergia < diasSupervivencia:
        diasSupervivencia = diasEnergia

    # Identificación de recurso(s) crítico(s) con formato limpio sin espacios sobrantes
    listaCriticos = ""
    cantidadCriticos = 0

    if diasOxigeno == diasSupervivencia:
        listaCriticos = "oxígeno"
        cantidadCriticos = cantidadCriticos + 1

    if diasProvisiones == diasSupervivencia:
        if listaCriticos != "":
            listaCriticos = listaCriticos + ", "
        listaCriticos = listaCriticos + "provisiones"
        cantidadCriticos = cantidadCriticos + 1

    if diasEnergia == diasSupervivencia:
        if listaCriticos != "":
            listaCriticos = listaCriticos + ", "
        listaCriticos = listaCriticos + "energía"
        cantidadCriticos = cantidadCriticos + 1

    if cantidadCriticos > 1:
        recursoCritico = "Varios recursos críticos (" + listaCriticos + ")"
    else:
        recursoCritico = listaCriticos

    return (diasSupervivencia, recursoCritico)


def verificarCombustibleRegreso(mision):
    """
    Propósito: evalúa si el combustible restante alcanza para el viaje de
               regreso; si no alcanza, marca la tripulación como varada y
               calcula los días estimados de supervivencia.
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
    Retorna: bool (True si el regreso es posible, False si queda varada).
    """
    print("\n========== VERIFICACIÓN FINAL DEL COMBUSTIBLE DE REGRESO ==========")
    combustibleDisponible = mision["combustible"]
    combustibleRegreso = mision["combustibleRegreso"]
    primeraVerificacion = not mision["regresoVerificado"]
    mision["regresoVerificado"] = True

    if combustibleDisponible >= combustibleRegreso:
        combustibleDespuesRegreso = combustibleDisponible - combustibleRegreso
        mision["regresoPosible"] = True
        mision["estadoActual"] = "Regreso posible"
        if primeraVerificacion:
            registrarEvento(mision, "Combustible de regreso verificado.")

        print("Estado de regreso: REGRESO POSIBLE")
        print("Combustible disponible: " + str(combustibleDisponible) + " unidades")
        print("Combustible requerido para regresar: " + str(combustibleRegreso) + " unidades")
        print("Combustible restante después del regreso: " + str(combustibleDespuesRegreso) + " unidades")
        return True
    else:
        mision["regresoPosible"] = False
        mision["estadoActual"] = "Tripulación varada"

        print("Estado de regreso: REGRESO NO POSIBLE")
        print("La tripulación ha quedado varada.")

        diasSupervivencia, recursoCritico = calcularDiasSupervivencia(
            mision["tripulantes"],
            mision["oxigeno"],
            mision["provisiones"],
            mision["energia"]
        )
        mision["diasSupervivencia"] = diasSupervivencia
        mision["recursoCritico"] = recursoCritico

        if primeraVerificacion:
            registrarEvento(mision, "Combustible de regreso insuficiente.")
            registrarEvento(mision, "Tripulación varada.")
            registrarEvento(mision, "Supervivencia estimada: " + str(diasSupervivencia) + " días.")

        print("Días estimados de supervivencia: " + str(diasSupervivencia) + " días")
        print("Recurso crítico: " + recursoCritico)
        return False


# ==============================================================================
# RUBRO: ESTADÍSTICAS Y ORDENAMIENTO PROPIO DE PUNTUACIONES (SECCIÓN 7.8)
# ==============================================================================

def ordenarPuntuaciones(puntuaciones, ascendente):
    """
    Propósito: retorna una copia ordenada de la lista de puntuaciones usando
               el algoritmo de ordenamiento burbuja (sin sort() ni sorted()).
    Parámetros:
        puntuaciones (list): lista de enteros con las puntuaciones obtenidas.
        ascendente (bool): True para menor a mayor, False para mayor a menor.
    Retorna: list nueva con las puntuaciones ordenadas.
    """
    listaOrdenada = []
    indice = 0
    while indice < len(puntuaciones):
        listaOrdenada.append(puntuaciones[indice])
        indice = indice + 1

    cantidad = len(listaOrdenada)
    pasada = 0

    while pasada < cantidad - 1:
        posicion = 0
        while posicion < cantidad - 1 - pasada:
            debeIntercambiar = False
            if ascendente and listaOrdenada[posicion] > listaOrdenada[posicion + 1]:
                debeIntercambiar = True
            elif not ascendente and listaOrdenada[posicion] < listaOrdenada[posicion + 1]:
                debeIntercambiar = True

            if debeIntercambiar:
                temporal = listaOrdenada[posicion]
                listaOrdenada[posicion] = listaOrdenada[posicion + 1]
                listaOrdenada[posicion + 1] = temporal
            posicion = posicion + 1
        pasada = pasada + 1

    return listaOrdenada


def calcularEstadisticas(puntuaciones):
    """
    Propósito: calcula cantidad, total, promedio, mayor y menor de una lista
               no vacía de puntuaciones mediante recorrido propio (sin sum(),
               min() ni max()).
    Parámetros:
        puntuaciones (list): lista no vacía de puntuaciones científicas.
    Retorna: dict con cantidad, total, promedio, mayor y menor.
    """
    cantidad = len(puntuaciones)
    totalPuntos = 0
    mayorPuntuacion = puntuaciones[0]
    menorPuntuacion = puntuaciones[0]
    indice = 0

    while indice < cantidad:
        valorActual = puntuaciones[indice]
        totalPuntos = totalPuntos + valorActual
        if valorActual > mayorPuntuacion:
            mayorPuntuacion = valorActual
        if valorActual < menorPuntuacion:
            menorPuntuacion = valorActual
        indice = indice + 1

    estadisticas = {
        "cantidad": cantidad,
        "total": totalPuntos,
        "promedio": totalPuntos / cantidad,
        "mayor": mayorPuntuacion,
        "menor": menorPuntuacion
    }
    return estadisticas


def consultarResultadosCientificos(puntuaciones):
    """
    Propósito: muestra las estadísticas científicas calculadas y permite
               ordenar las puntuaciones ascendente o descendentemente.
    Parámetros:
        puntuaciones (list): lista de puntuaciones científicas registradas.
    Retorna: None.
    """
    print("\n========== REGISTRO DE RESULTADOS CIENTÍFICOS ==========")
    if len(puntuaciones) == 0:
        print("No se han registrado actividades científicas todavía.")
    else:
        estadisticas = calcularEstadisticas(puntuaciones)

        print("Puntuaciones registradas: " + str(puntuaciones))
        print("Cantidad de actividades realizadas: " + str(estadisticas["cantidad"]))
        print("Total de puntos científicos: " + str(estadisticas["total"]))
        print("Promedio por actividad: " + str(round(estadisticas["promedio"], 2)))
        print("Mayor puntuación: " + str(estadisticas["mayor"]))
        print("Menor puntuación: " + str(estadisticas["menor"]))

        print("\n¿Desea ordenar las puntuaciones?")
        print("1. Menor a mayor (ascendente)")
        print("2. Mayor a menor (descendente)")
        print("3. Volver al menú principal")
        opcionOrden = leerEnteroPositivo("Seleccione una opción: ", False)

        match opcionOrden:
            case 1:
                ordenadas = ordenarPuntuaciones(puntuaciones, True)
                print("Puntuaciones (menor a mayor): " + str(ordenadas))
            case 2:
                ordenadas = ordenarPuntuaciones(puntuaciones, False)
                print("Puntuaciones (mayor a menor): " + str(ordenadas))
            case 3:
                print("Regresando al menú principal...")
            case _:
                print("Opción no válida.")


# ==============================================================================
# RUBRO: CONSULTA DE ESTADO, BITÁCORA Y RESUMEN FINAL (SECCIÓN 7.3 Y 7.11)
# ==============================================================================

def consultarEstadoMision(mision):
    """
    Propósito: muestra en consola el estado actual y los recursos vigentes de
               la misión preparada.
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
    Retorna: None.
    """
    print("\n========== ESTADO ACTUAL DE LA MISIÓN ==========")
    print("Nombre de la misión: " + mision["nombre"])
    print("Destino: " + mision["destino"])
    print("Tripulantes: " + str(mision["tripulantes"]))
    print("Estado actual: " + mision["estadoActual"])
    print("Nivel de riesgo: " + mision["nivelRiesgo"])
    if mision["nivelRiesgo"] != "Sin evaluar":
        if mision["soporteTripulacion"]:
            print("Soporte de tripulación: Suficiente")
        else:
            print("Soporte de tripulación: Insuficiente")
        if mision["margenBajo"]:
            print("Margen adicional de combustible: Bajo o Insuficiente")
        else:
            print("Margen adicional de combustible: Adecuado")
    print("Días transcurridos: " + str(mision["diasTranscurridos"]) + " / " + str(mision["diasIda"]))
    print("Combustible actual: " + str(mision["combustible"]) + " unidades")
    print("Combustible requerido para regresar: " + str(mision["combustibleRegreso"]) + " unidades")
    print("Oxígeno actual: " + str(mision["oxigeno"]) + " unidades")
    print("Energía actual: " + str(mision["energia"]) + " unidades")
    print("Provisiones actuales: " + str(mision["provisiones"]) + " unidades")
    print("Actividades realizadas: " + str(mision["actividadesRealizadas"]))
    print("Muestras recolectadas: " + str(mision["muestrasRecolectadas"]))
    print("Puntos científicos: " + str(mision["puntosCientificos"]))
    if mision["regresoVerificado"]:
        if mision["regresoPosible"]:
            print("Regreso posible: Sí")
        else:
            print("Regreso posible: No")
    if mision["estadoActual"] == "Tripulación varada":
        print("Días estimados de supervivencia: " + str(mision["diasSupervivencia"]) + " días")
        print("Recurso crítico: " + mision["recursoCritico"])


def consultarBitacora(bitacora):
    """
    Propósito: muestra de forma numerada y cronológica todos los eventos
               registrados en la bitácora de la misión.
    Parámetros:
        bitacora (list): lista de cadenas con los eventos de la misión.
    Retorna: None.
    """
    print("\n========== BITÁCORA DE LA MISIÓN ==========")
    if len(bitacora) == 0:
        print("La bitácora no contiene eventos registrados.")
    else:
        indice = 0
        while indice < len(bitacora):
            print(str(indice + 1) + ". " + bitacora[indice])
            indice = indice + 1


def determinarEstadoFinal(mision):
    """
    Propósito: determina el estado final oficial de la misión según las cuatro
               categorías de la consigna (exitosa, parcialmente exitosa, sin
               exploración o fallida).
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
    Retorna: str con la clasificación final de la misión.
    """
    if not mision["enDestino"]:
        estadoFinal = "Misión fallida"
    else:
        puedeRegresar = mision["combustible"] >= mision["combustibleRegreso"]
        if mision["actividadesRealizadas"] >= 1 and puedeRegresar:
            estadoFinal = "Misión exitosa"
        elif mision["actividadesRealizadas"] >= 1 and not puedeRegresar:
            estadoFinal = "Misión parcialmente exitosa"
        elif mision["actividadesRealizadas"] == 0 and puedeRegresar:
            estadoFinal = "Misión sin exploración"
        else:
            # Llegó al destino pero sin actividades científicas y sin combustible de regreso
            estadoFinal = "Misión fallida"

    return estadoFinal


def mostrarResumenFinal(mision):
    """
    Propósito: genera el reporte integral de la misión (información general,
               recursos, exploración, evaluación de regreso y estado final).
    Parámetros:
        mision (dict): diccionario con el estado actual de la misión.
    Retorna: str con el estado final determinado.
    """
    if mision["enDestino"] and not mision["regresoVerificado"]:
        verificarCombustibleRegreso(mision)

    estadoFinal = determinarEstadoFinal(mision)
    diferenciaRegreso = mision["combustible"] - mision["combustibleRegreso"]

    print("\n================ RESULTADO FINAL DE LA MISIÓN ================")
    print("[1. Información de la misión]")
    print("  Nombre: " + mision["nombre"])
    print("  Destino: " + mision["destino"])
    print("  Valor científico del destino: " + str(mision["valorCientificoDestino"]) + " puntos")
    print("  Tripulantes: " + str(mision["tripulantes"]))
    print("  Duración prevista (ida): " + str(mision["diasIda"]) + " días")
    print("  Días realmente completados: " + str(mision["diasTranscurridos"]) + " días")

    print("[2. Recursos]")
    print("  Combustible restante: " + str(mision["combustible"]) + " unidades")
    print("  Combustible requerido para regresar: " + str(mision["combustibleRegreso"]) + " unidades")
    print("  Diferencia de combustible para el regreso: " + str(diferenciaRegreso) + " unidades")
    print("  Oxígeno restante: " + str(mision["oxigeno"]) + " unidades")
    print("  Energía restante: " + str(mision["energia"]) + " unidades")
    print("  Provisiones restantes: " + str(mision["provisiones"]) + " unidades")

    print("[3. Exploración]")
    print("  Actividades realizadas: " + str(mision["actividadesRealizadas"]))
    print("  Muestras recolectadas: " + str(mision["muestrasRecolectadas"]))
    print("  Puntos científicos obtenidos: " + str(mision["puntosCientificos"]))

    print("[4. Regreso]")
    if mision["enDestino"]:
        if mision["combustible"] >= mision["combustibleRegreso"]:
            print("  Estado de regreso: REGRESO POSIBLE")
            print("  Combustible disponible: " + str(mision["combustible"]) + " unidades")
            print("  Combustible requerido para regresar: " + str(mision["combustibleRegreso"]) + " unidades")
            print("  Combustible estimado después del regreso: " + str(diferenciaRegreso) + " unidades")
        else:
            print("  Estado de regreso: REGRESO NO POSIBLE (Tripulación varada)")
            print("  Días estimados de supervivencia: " + str(mision["diasSupervivencia"]) + " días")
            print("  Recurso limitante: " + mision["recursoCritico"])
    else:
        print("  La nave no alcanzó el destino; no aplica evaluación de regreso.")

    print("--------------------------------------------------------------")
    print("ESTADO FINAL DE LA MISIÓN: " + estadoFinal)
    print("==============================================================")
    return estadoFinal


# ==============================================================================
# RUBRO: FUNCIÓN PRINCIPAL — COORDINACIÓN DEL MENÚ Y REGLAS DE OPERACIÓN
# ==============================================================================

def ejecutarSistema():
    """
    Propósito: coordina el menú principal del sistema Misión Órbita y hace
               cumplir todas las reglas de operación basadas en el estado.
    Parámetros: ninguno.
    Retorna: None.
    """
    catalogoDestinos = crearCatalogoDestinos()
    mision = None
    sistemaActivo = True

    while sistemaActivo:
        print("\n================ MENÚ PRINCIPAL: MISIÓN ÓRBITA ================")
        print("1. Preparar una nueva misión")
        print("2. Consultar estado de la misión")
        print("3. Evaluar condiciones de lanzamiento")
        print("4. Iniciar viaje")
        print("5. Realizar exploración")
        print("6. Verificar condiciones para el regreso")
        print("7. Consultar bitácora")
        print("8. Consultar y buscar destinos")
        print("9. Consultar resultados científicos y estadísticas")
        print("10. Consultar resultados finales de la misión")
        print("11. Finalizar programa")

        opcion = leerEnteroPositivo("Seleccione una opción: ", False)

        match opcion:
            case 1:
                mision = prepararNuevaMision(DESTINOS_NOMBRES, catalogoDestinos)

            case 2:
                if mision is None:
                    print("No existe una misión preparada. Seleccione primero la opción 1.")
                else:
                    consultarEstadoMision(mision)

            case 3:
                if mision is None:
                    print("No existe una misión preparada. Seleccione primero la opción 1.")
                elif mision["enDestino"] or mision["viajeFallido"]:
                    print("La misión ya fue ejecutada. Prepare una nueva misión para volver a evaluar.")
                elif mision["autorizada"]:
                    print("El lanzamiento ya fue autorizado.")
                elif mision["estadoActual"] == "No autorizada":
                    print("El lanzamiento ya fue evaluado y rechazado. Prepare una nueva misión para reintentar.")
                else:
                    evaluarCondicionesLanzamiento(mision)

            case 4:
                if mision is None:
                    print("Operación denegada: debe preparar una misión antes de iniciar el viaje.")
                elif not mision["autorizada"]:
                    print("Operación denegada: el lanzamiento no ha sido autorizado.")
                elif mision["enDestino"]:
                    print("Operación denegada: la nave ya alcanzó su destino.")
                elif mision["viajeFallido"]:
                    print("Operación denegada: el viaje de esta misión ya falló.")
                else:
                    simularViaje(mision)

            case 5:
                if mision is None:
                    print("Operación denegada: no existe una misión preparada.")
                elif not mision["enDestino"]:
                    print("Operación denegada: la nave aún no ha alcanzado el destino.")
                elif mision["exploracionCompletada"]:
                    print("Operación denegada: la exploración ya fue completada.")
                else:
                    ejecutarExploracion(mision)

            case 6:
                if mision is None:
                    print("Operación denegada: no existe una misión preparada.")
                elif not mision["enDestino"]:
                    print("Operación denegada: la nave debe estar en el destino para verificar el regreso.")
                else:
                    verificarCombustibleRegreso(mision)

            case 7:
                if mision is None:
                    print("No existe una misión preparada.")
                else:
                    consultarBitacora(mision["bitacora"])

            case 8:
                print("\n--- Gestión de destinos ---")
                print("1. Consultar todos los destinos")
                print("2. Buscar un destino por nombre")
                subOpcion = leerEnteroPositivo("Seleccione una opción: ", False)
                match subOpcion:
                    case 1:
                        consultarDestinos(DESTINOS_NOMBRES, catalogoDestinos)
                    case 2:
                        print("(La búsqueda no distingue mayúsculas de minúsculas)")
                        nombreBuscado = input("Ingrese el nombre del destino a buscar: ")
                        resultado = buscarDestinoPorNombre(DESTINOS_NOMBRES, catalogoDestinos, nombreBuscado)
                        if resultado is not None:
                            print("Destino encontrado: " + resultado["nombre"]
                                  + " | Ida: " + str(resultado["diasIda"]) + " días"
                                  + " | Regreso: " + str(resultado["diasRegreso"]) + " días"
                                  + " | Valor científico: " + str(resultado["valorCientifico"]) + " puntos")
                        else:
                            print("El destino '" + nombreBuscado.strip() + "' no se encuentra registrado.")
                    case _:
                        print("Opción no válida.")

            case 9:
                if mision is None:
                    print("No existe una misión preparada.")
                else:
                    consultarResultadosCientificos(mision["puntuaciones"])

            case 10:
                if mision is None:
                    print("No existe una misión preparada.")
                # La misión debe haber concluido el viaje (llegada o fallo) para tener resultado final
                elif not mision["enDestino"] and not mision["viajeFallido"]:
                    print("La misión aún no ha concluido. Complete el viaje para ver el resultado final.")
                else:
                    mostrarResumenFinal(mision)

            case 11:
                print("Finalizando el sistema Misión Órbita. ¡Hasta pronto!")
                sistemaActivo = False

            case _:
                print("Opción no válida. Seleccione un número del 1 al 11.")


# ==============================================================================
# PUNTO DE ENTRADA DEL PROGRAMA
# ==============================================================================
if __name__ == "__main__":
    ejecutarSistema()