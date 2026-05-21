from app.config.settings import APP_NAME, APP_VERSION, ADMIN_USER
from app.usuarios.gestor import registrar_usuario, listar_usuarios, buscar_usuario


def mostrar_menu():
    print(f"\n{'=' * 40}")
    print(f"  {APP_NAME} v{APP_VERSION}")
    print(f"  Usuario administrador: {ADMIN_USER}")
    print(f"{'=' * 40}")
    print("  1. Registrar usuario")
    print("  2. Listar usuarios")
    print("  3. Buscar usuario")
    print("  4. Salir")
    print(f"{'=' * 40}")


def main():
    while True:
        mostrar_menu()
        try:
            opcion = input("Selecciona una opción: ").strip()

            if opcion == "1":
                registrar_usuario()
            elif opcion == "2":
                listar_usuarios()
            elif opcion == "3":
                buscar_usuario()
            elif opcion == "4":
                print("\nCerrando el sistema. ¡Hasta luego!\n")
                break
            else:
                print("\n✘ Opción no válida. Intenta de nuevo.")

        except KeyboardInterrupt:
            print("\n\nSesión interrumpida por el usuario.")
            break


if __name__ == "__main__":
    main()
