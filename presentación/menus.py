from auxiliares.validaciones import (
    solicitar_booleano,
    solicitar_entero_positivo,
    solicitar_texto_no_vacio,
)
from negocio.albums_negocio import AlbumsNegocio
from negocio.comments_negocio import CommentsNegocio
from negocio.photos_negocio import PhotosNegocio
from negocio.posts_negocio import PostsNegocio
from negocio.todos_negocio import TodosNegocio
from negocio.users_negocio import UsersNegocio
from presentación.vistas import (
    mostrar_lista_registros,
    mostrar_mensaje_eliminacion,
    mostrar_registro_unico,
)


def _imprimir_opciones_crud(nombre_recurso: str, singular: str) -> str:
    print(f"\n=== Menú {nombre_recurso} ===")
    print(f"1. Consultar todos los {nombre_recurso.lower()}")
    print(f"2. Consultar {singular} por ID")
    print(f"3. Crear {singular}")
    print(f"4. Actualizar {singular}")
    print(f"5. Eliminar {singular}")
    print("6. Regresar al menú principal")
    return input("Seleccione una opción: ").strip()


def menu_posts() -> None:
    while True:
        opcion = _imprimir_opciones_crud("Posts", "post")
        if opcion == "1":
            exito, res = PostsNegocio.listar_todos()
            mostrar_lista_registros(exito, res)
        elif opcion == "2":
            pid = solicitar_entero_positivo("Ingrese ID del post: ")
            exito, res = PostsNegocio.obtener_por_id(pid)
            mostrar_registro_unico(exito, res)
        elif opcion == "3":
            uid = solicitar_entero_positivo("Ingrese userId: ")
            title = solicitar_texto_no_vacio("Ingrese título: ")
            body = solicitar_texto_no_vacio("Ingrese contenido: ")
            exito, res = PostsNegocio.crear(uid, title, body)
            mostrar_registro_unico(exito, res, "Creación")
        elif opcion == "4":
            pid = solicitar_entero_positivo("Ingrese ID del post a actualizar: ")
            uid = solicitar_entero_positivo("Ingrese nuevo userId: ")
            title = solicitar_texto_no_vacio("Ingrese nuevo título: ")
            body = solicitar_texto_no_vacio("Ingrese nuevo contenido: ")
            exito, res = PostsNegocio.actualizar(pid, uid, title, body)
            mostrar_registro_unico(exito, res, "Actualización")
        elif opcion == "5":
            pid = solicitar_entero_positivo("Ingrese ID del post a eliminar: ")
            exito, msg = PostsNegocio.eliminar(pid)
            mostrar_mensaje_eliminacion(exito, msg)
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente nuevamente.")


def menu_comments() -> None:
    while True:
        opcion = _imprimir_opciones_crud("Comments", "comment")
        if opcion == "1":
            exito, res = CommentsNegocio.listar_todos()
            mostrar_lista_registros(exito, res)
        elif opcion == "2":
            cid = solicitar_entero_positivo("Ingrese ID del comment: ")
            exito, res = CommentsNegocio.obtener_por_id(cid)
            mostrar_registro_unico(exito, res)
        elif opcion == "3":
            post_id = solicitar_entero_positivo("Ingrese postId: ")
            name = solicitar_texto_no_vacio("Ingrese nombre: ")
            email = solicitar_texto_no_vacio("Ingrese email: ")
            body = solicitar_texto_no_vacio("Ingrese comentario: ")
            exito, res = CommentsNegocio.crear(post_id, name, email, body)
            mostrar_registro_unico(exito, res, "Creación")
        elif opcion == "4":
            cid = solicitar_entero_positivo("Ingrese ID del comment a actualizar: ")
            post_id = solicitar_entero_positivo("Ingrese nuevo postId: ")
            name = solicitar_texto_no_vacio("Ingrese nuevo nombre: ")
            email = solicitar_texto_no_vacio("Ingrese nuevo email: ")
            body = solicitar_texto_no_vacio("Ingrese nuevo comentario: ")
            exito, res = CommentsNegocio.actualizar(cid, post_id, name, email, body)
            mostrar_registro_unico(exito, res, "Actualización")
        elif opcion == "5":
            cid = solicitar_entero_positivo("Ingrese ID del comment a eliminar: ")
            exito, msg = CommentsNegocio.eliminar(cid)
            mostrar_mensaje_eliminacion(exito, msg)
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente nuevamente.")


def menu_albums() -> None:
    while True:
        opcion = _imprimir_opciones_crud("Albums", "album")
        if opcion == "1":
            exito, res = AlbumsNegocio.listar_todos()
            mostrar_lista_registros(exito, res)
        elif opcion == "2":
            aid = solicitar_entero_positivo("Ingrese ID del album: ")
            exito, res = AlbumsNegocio.obtener_por_id(aid)
            mostrar_registro_unico(exito, res)
        elif opcion == "3":
            uid = solicitar_entero_positivo("Ingrese userId: ")
            title = solicitar_texto_no_vacio("Ingrese título del álbum: ")
            exito, res = AlbumsNegocio.crear(uid, title)
            mostrar_registro_unico(exito, res, "Creación")
        elif opcion == "4":
            aid = solicitar_entero_positivo("Ingrese ID del album a actualizar: ")
            uid = solicitar_entero_positivo("Ingrese nuevo userId: ")
            title = solicitar_texto_no_vacio("Ingrese nuevo título del álbum: ")
            exito, res = AlbumsNegocio.actualizar(aid, uid, title)
            mostrar_registro_unico(exito, res, "Actualización")
        elif opcion == "5":
            aid = solicitar_entero_positivo("Ingrese ID del album a eliminar: ")
            exito, msg = AlbumsNegocio.eliminar(aid)
            mostrar_mensaje_eliminacion(exito, msg)
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente nuevamente.")


def menu_photos() -> None:
    while True:
        opcion = _imprimir_opciones_crud("Photos", "photo")
        if opcion == "1":
            exito, res = PhotosNegocio.listar_todos()
            mostrar_lista_registros(exito, res)
        elif opcion == "2":
            pid = solicitar_entero_positivo("Ingrese ID de la photo: ")
            exito, res = PhotosNegocio.obtener_por_id(pid)
            mostrar_registro_unico(exito, res)
        elif opcion == "3":
            album_id = solicitar_entero_positivo("Ingrese albumId: ")
            title = solicitar_texto_no_vacio("Ingrese título: ")
            url = solicitar_texto_no_vacio("Ingrese URL de la imagen: ")
            thumb = solicitar_texto_no_vacio("Ingrese thumbnailUrl: ")
            exito, res = PhotosNegocio.crear(album_id, title, url, thumb)
            mostrar_registro_unico(exito, res, "Creación")
        elif opcion == "4":
            pid = solicitar_entero_positivo("Ingrese ID de la photo a actualizar: ")
            album_id = solicitar_entero_positivo("Ingrese nuevo albumId: ")
            title = solicitar_texto_no_vacio("Ingrese nuevo título: ")
            url = solicitar_texto_no_vacio("Ingrese nueva URL: ")
            thumb = solicitar_texto_no_vacio("Ingrese nueva thumbnailUrl: ")
            exito, res = PhotosNegocio.actualizar(pid, album_id, title, url, thumb)
            mostrar_registro_unico(exito, res, "Actualización")
        elif opcion == "5":
            pid = solicitar_entero_positivo("Ingrese ID de la photo a eliminar: ")
            exito, msg = PhotosNegocio.eliminar(pid)
            mostrar_mensaje_eliminacion(exito, msg)
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente nuevamente.")


def menu_todos() -> None:
    while True:
        opcion = _imprimir_opciones_crud("Todos", "todo")
        if opcion == "1":
            exito, res = TodosNegocio.listar_todos()
            mostrar_lista_registros(exito, res)
        elif opcion == "2":
            tid = solicitar_entero_positivo("Ingrese ID del todo: ")
            exito, res = TodosNegocio.obtener_por_id(tid)
            mostrar_registro_unico(exito, res)
        elif opcion == "3":
            uid = solicitar_entero_positivo("Ingrese userId: ")
            title = solicitar_texto_no_vacio("Ingrese título de la tarea: ")
            completed = solicitar_booleano("¿Está completada?")
            exito, res = TodosNegocio.crear(uid, title, completed)
            mostrar_registro_unico(exito, res, "Creación")
        elif opcion == "4":
            tid = solicitar_entero_positivo("Ingrese ID del todo a actualizar: ")
            uid = solicitar_entero_positivo("Ingrese nuevo userId: ")
            title = solicitar_texto_no_vacio("Ingrese nuevo título de la tarea: ")
            completed = solicitar_booleano("¿Está completada?")
            exito, res = TodosNegocio.actualizar(tid, uid, title, completed)
            mostrar_registro_unico(exito, res, "Actualización")
        elif opcion == "5":
            tid = solicitar_entero_positivo("Ingrese ID del todo a eliminar: ")
            exito, msg = TodosNegocio.eliminar(tid)
            mostrar_mensaje_eliminacion(exito, msg)
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente nuevamente.")


def menu_users() -> None:
    while True:
        opcion = _imprimir_opciones_crud("Users", "user")
        if opcion == "1":
            exito, res = UsersNegocio.listar_todos()
            mostrar_lista_registros(exito, res)
        elif opcion == "2":
            uid = solicitar_entero_positivo("Ingrese ID del user: ")
            exito, res = UsersNegocio.obtener_por_id(uid)
            mostrar_registro_unico(exito, res)
        elif opcion == "3":
            name = solicitar_texto_no_vacio("Ingrese nombre completo: ")
            username = solicitar_texto_no_vacio("Ingrese nombre de usuario: ")
            email = solicitar_texto_no_vacio("Ingrese email: ")
            phone = solicitar_texto_no_vacio("Ingrese teléfono: ")
            website = solicitar_texto_no_vacio("Ingrese sitio web: ")
            exito, res = UsersNegocio.crear(name, username, email, phone, website)
            mostrar_registro_unico(exito, res, "Creación")
        elif opcion == "4":
            uid = solicitar_entero_positivo("Ingrese ID del user a actualizar: ")
            name = solicitar_texto_no_vacio("Ingrese nuevo nombre completo: ")
            username = solicitar_texto_no_vacio("Ingrese nuevo nombre de usuario: ")
            email = solicitar_texto_no_vacio("Ingrese nuevo email: ")
            phone = solicitar_texto_no_vacio("Ingrese nuevo teléfono: ")
            website = solicitar_texto_no_vacio("Ingrese nuevo sitio web: ")
            exito, res = UsersNegocio.actualizar(uid, name, username, email, phone, website)
            mostrar_registro_unico(exito, res, "Actualización")
        elif opcion == "5":
            uid = solicitar_entero_positivo("Ingrese ID del user a eliminar: ")
            exito, msg = UsersNegocio.eliminar(uid)
            mostrar_mensaje_eliminacion(exito, msg)
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente nuevamente.")


def iniciar_menu_principal() -> None:
    while True:
        print("\n==========================================")
        print("  API REST JSONPlaceholder - Menú Principal")
        print("==========================================")
        print("1. Gestión de Posts (Referencia)")
        print("2. Gestión de Comments")
        print("3. Gestión de Albums")
        print("4. Gestión de Photos")
        print("5. Gestión de Todos")
        print("6. Gestión de Users")
        print("7. Salir")

        opcion = input("Seleccione un recurso: ").strip()

        if opcion == "1":
            menu_posts()
        elif opcion == "2":
            menu_comments()
        elif opcion == "3":
            menu_albums()
        elif opcion == "4":
            menu_photos()
        elif opcion == "5":
            menu_todos()
        elif opcion == "6":
            menu_users()
        elif opcion == "7":
            print("Saliendo de la aplicación...")
            break
        else:
            print("Opción inválida. Seleccione un número entre 1 y 7.")