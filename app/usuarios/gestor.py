from app.usuarios.validaciones import validar_nombre, validar_edad, validar_correo

# Lista en memoria que almacena los usuarios registrados
_usuarios = []


def registrar_usuario():
    """Solicita datos al usuario, los valida y los guarda en la lista."""
    print("\n--- Registrar nuevo usuario ---")
    try:
        nombre = validar_nombre(input("Nombre: "))
        edad   = validar_edad(input("Edad: "))
        correo = validar_correo(input("Correo electrónico: "))

        usuario = {"nombre": nombre, "edad": edad, "correo": correo}
        _usuarios.append(usuario)
        print(f"\n✔ Usuario '{nombre}' registrado correctamente.")

    except ValueError as e:
        print(f"\n✘ Error de validación: {e}")
    except Exception as e:
        print(f"\n✘ Error inesperado: {e}")


def listar_usuarios():
    """Muestra todos los usuarios registrados."""
    print("\n--- Lista de usuarios ---")
    if not _usuarios:
        print("No hay usuarios registrados.")
        return

    for i, u in enumerate(_usuarios, start=1):
        print(f"{i}. {u['nombre']} | Edad: {u['edad']} | Correo: {u['correo']}")


def buscar_usuario():
    """Busca un usuario por nombre (búsqueda parcial, sin distinguir mayúsculas)."""
    print("\n--- Buscar usuario ---")
    try:
        termino = validar_nombre(input("Ingresa el nombre a buscar: "))
        resultados = [
            u for u in _usuarios
            if termino.lower() in u["nombre"].lower()
        ]

        if not resultados:
            print(f"No se encontraron usuarios con el nombre '{termino}'.")
        else:
            print(f"\nResultados encontrados: {len(resultados)}")
            for u in resultados:
                print(f"  → {u['nombre']} | Edad: {u['edad']} | Correo: {u['correo']}")

    except ValueError as e:
        print(f"\n✘ Error: {e}")
