from collections import namedtuple, Counter, defaultdict
from datetime import date

# Nombres de los días de la semana
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

Mensaje = namedtuple('Mensaje', ['fecha', 'hora', 'usuario', 'texto'])

def calcula_rango_fechas(mensajes: list[Mensaje])-> tuple[date, date] | None:
    """
    Devuelve el rango de fechas de los mensajes recibidos.

    Parametros:
    mensajes (list[Mensaje]): Lista de mensajes (ordenados cronológicamente).

    Devuelve:
    tuple[date, date] | None: Tupla con la fecha del primer y último mensaje, o None si la lista está vacía.
    """
    if mensajes == []:
        return None
    Ultimo = mensajes[-1].fecha
    Primero = mensajes[0].fecha 
    return Primero,Ultimo

def filtra_mensajes_por_fechas(mensajes: list[Mensaje], fecha_inicio: date|None=None, fecha_fin: date|None=None) -> list[Mensaje]:
    """
    Filtra los mensajes comprendidos entre dos fechas (inclusive). Si
    alguna de las fechas es None, no se aplica ese límite.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    fecha_inicio (date|None): Fecha de inicio (inclusive) o None.
    fecha_fin (date|None): Fecha de fin (inclusive) o None.

    Devuelve:
    list[Mensaje]: Lista de mensajes filtrados.
    """
    msg_comprendidos = []
    for msg in mensajes:
        if (fecha_inicio == None or msg.fecha >= fecha_inicio) and (fecha_fin == None or msg.fecha <= fecha_fin):
            msg_comprendidos.append(msg)
    return msg_comprendidos

def cuenta_mensajes_por_usuario(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por usuario.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por usuario.
    """

    Usuarios = []
    for msg in mensajes:
        Usuarios.append(msg.usuario)
    Conteo = Counter(Usuarios)
    return Conteo

def cuenta_mensajes_por_hora(mensajes: list[Mensaje]) -> dict[int, int]:
    """
    Devuelve un diccionario con el número de mensajes por hora del día (0-23).

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[int, int]: Diccionario con el conteo de mensajes por hora.
    """    
    msg_hora = []
    for msg in mensajes:
        msg_hora.append(msg.hora.hour)
    msgs_hora = Counter(msg_hora)
    return msgs_hora
def cuenta_mensajes_por_dia_semana(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por día de la semana.
    Las claves deben ser los nombres de los días: Lunes, Martes...

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por día de la semana.
    """
    dia_msg = []
    msgs_count = []
    for msg in mensajes:
        dia_msg.append(msg.fecha.weekday())
    for m in dia_msg:
        msgs_count.append(DIAS_SEMANA[m])
    Conteo = Counter(msgs_count)
    return Conteo

def calcula_longitud_media_por_usuario(mensajes: list[Mensaje]) -> dict[str, float]:
    """
    Devuelve un diccionario con la longitud media de los mensajes por usuario.

    Parámetros: 
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, float]: Diccionario con la longitud media de los mensajes por usuario.
    """
    longitudes_usuario = defaultdict(list)
    for m in mensajes:
        longitudes_usuario[m.usuario].append(len(m.texto))
    for u in longitudes_usuario:
        longitudes_usuario[u] = sum(longitudes_usuario[u])/len(longitudes_usuario[u])
    return longitudes_usuario

def detecta_dia_mas_activo(mensajes: list[Mensaje]) -> tuple[date, int]|None:
    """Devuelve una tupla (fecha, numero_mensajes) del día con más actividad.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    tuple[date, int]|None: Tupla con la fecha y el número de mensajes, o None si no hay mensajes.
    """
    if len(mensajes) == 0:
        return None
    dias = defaultdict(int)
    for m in mensajes:
        dias[m.fecha] += 1
    max = [None,0]
    for dia,msgs in dias.items():
        if msgs > max[1]:
            max = [dia,msgs]
    return max
def analiza_palabras_caracteristicas(mensajes: list[Mensaje], usuario: str, n: int = 100) -> list[tuple[str, int]]:
    """
    Devuelve una lista de tuplas (palabra, recuento) con las n palabras más características de un usuario.
    Los recuentos se calculan sumando las apariciones de las palabras en mensajes del usuario y restando las 
    apariciones de esas palabras en mensajes de otros usuarios.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    usuario (str): Nombre del usuario a analizar.
    n (int): Número de palabras más características a devolver.

    Devuelve:
    list[tuple[str, int]]: Lista de n tuplas (palabra, recuento) ordenadas por recuento descendente.
    """
    Contador = Counter()
    for m in mensajes:
        palabras = (m.texto.lower().split())
        for p in palabras:
            if p.isalpha() and m.usuario == usuario:
                Contador[p] +=1
            else:
                Contador[p] -=1
    return Contador.most_common(n)