def validar_nombre(nombre):
    """
    Verifica que el nombre no esté vacío ni tenga solo espacios.
    Lanza ValueError si no es válido.
    """
    if not nombre or not nombre.strip():
        raise ValueError("El nombre no puede estar vacío.")
    if any(char.isdigit() for char in nombre):
        raise ValueError("El nombre no puede contener números.")
    return nombre.strip()


def validar_edad(edad_str):
    """
    Convierte y valida la edad.
    Lanza ValueError si no es un número entero positivo dentro del rango permitido.
    """
    try:
        edad = int(edad_str)
    except ValueError:
        raise ValueError("La edad debe ser un número entero.")

    if edad < 0 or edad > 120:
        raise ValueError("La edad debe estar entre 0 y 120 años.")

    return edad


def validar_correo(correo):
    """
    Verifica que el correo tenga formato básico válido (contiene @ y punto).
    Lanza ValueError si no es válido.
    """
    if not correo or "@" not in correo or "." not in correo.split("@")[-1]:
        raise ValueError("El correo electrónico no es válido.")
    return correo.strip().lower()
