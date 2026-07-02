# ==============================================================================
# SISTEMA DE INVENTARIO HOSPITALARIO (TODO EN UN SOLO ARCHIVO CON PERSISTENCIA)
# ==============================================================================
import os
from datetime import datetime

# ------------------------------------------------------------------------------
# 1. CLASE PRODUCTO
# ------------------------------------------------------------------------------
class Producto:
    """Clase que representa un producto médico en el inventario."""
    
    def __init__(self, codigo, nombre, categoria, cantidad, precio, fecha_vencimiento):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.cantidad = int(cantidad)
        self.precio = float(precio)
        self.fecha_vencimiento = fecha_vencimiento

    def obtener_valor_total(self):
        """Calcula el valor monetario total del stock de este producto."""
        return self.cantidad * self.precio

    def formatear_para_archivo(self):
        """Convierte los atributos del objeto en una línea de texto para el archivo .txt"""
        return f"{self.codigo};{self.nombre};{self.categoria};{self.cantidad};{self.precio};{self.fecha_vencimiento}\n"

    def __str__(self):
        """Representación visual en consola del producto."""
        return (f"Código: {self.codigo} | Nombre: {self.nombre:<15} | "
                f"Categoría: {self.categoria:<12} | Stock: {self.cantidad:<4} | "
                f"Precio: ${self.precio:<6.2f} | Vence: {self.fecha_vencimiento}")


# ------------------------------------------------------------------------------
# 2. CLASE INVENTARIO (GESTIÓN MEDIANTE LISTAS Y ARCHIVOS)
# ------------------------------------------------------------------------------
class Inventario:
    """Clase que gestiona la lista de productos y el almacenamiento en productos.txt"""
    
    def __init__(self, ruta_archivo="/home/cristian/ia-prompt/productos.txt"):
        # Se utiliza una LISTA para almacenar los productos tal como lo pide el requisito
        self.lista_productos = []
        self.ruta_archivo = ruta_archivo
        # Carga automática al inicializar el objeto
        self.cargar_productos_automatico()

    def guardar_productos_automatico(self):
        """Guarda de forma automática toda la lista en el archivo de texto."""
        try:
            with open(self.ruta_archivo, "w", encoding="utf-8") as archivo:
                for prod in self.lista_productos:
                    archivo.write(prod.formatear_para_archivo())
        except Exception as e:
            print(f"❌ Error crítico al guardar en el archivo: {e}")

    def cargar_productos_automatico(self):
        """Carga automáticamente los datos del archivo .txt al iniciar el programa."""
        if not os.path.exists(self.ruta_archivo):
            print("ℹ️ Archivo 'productos.txt' no detectado. Se iniciará un inventario nuevo.")
            return

        try:
            with open(self.ruta_archivo, "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    linea = linea.strip()
                    if not linea:
                        continue
                    # Separamos las variables usando el punto y coma ';'
                    datos = linea.split(";")
                    if len(datos) == 6:
                        cod, nom, cat, cant, prec, fecha = datos
                        nuevo_prod = Producto(cod, nom, cat, int(cant), float(prec), fecha)
                        self.lista_productos.append(nuevo_prod)
            # Mensaje indicando si la carga fue exitosa
            print(f"✅ ¡Carga de datos exitosa! Se restauraron {len(self.lista_productos)} productos desde el archivo.")
        except Exception as e:
            print(f"❌ Error al cargar los datos automáticos: {e}")

    def registrar_producto(self, codigo, nombre, categoria, cantidad, precio, fecha_vencimiento):
        """Valida que el código no esté repetido antes de añadirlo a la lista."""
        if self.buscar_por_codigo(codigo) is not None:
            print("❌ Error: Ya existe un producto con ese código.")
            return False
        
        nuevo = Producto(codigo, nombre, categoria, cantidad, precio, fecha_vencimiento)
        self.lista_productos.append(nuevo)
        self.guardar_productos_automatico() # Guardado automático
        print("✅ Producto registrado y guardado en productos.txt exitosamente.")
        return True

    def buscar_por_codigo(self, codigo):
        """Busca un producto recorriendo la lista elemento por elemento."""
        for prod in self.lista_productos:
            if prod.codigo == codigo:
                return prod
        return None

    def buscar_por_nombre(self, nombre_buscar):
        """Busca productos cuyo nombre contenga el texto ingresado."""
        coincidencias = []
        for prod in self.lista_productos:
            if nombre_buscar.lower() in prod.nombre.lower():
                coincidencias.append(prod)
        return coincidencias

    def eliminar_producto(self, codigo):
        """Elimina un producto de la lista y actualiza el archivo txt."""
        producto = self.buscar_por_codigo(codigo)
        if producto:
            self.lista_productos.remove(producto)
            self.guardar_productos_automatico()
            print("🗑️ Producto eliminado del sistema y del archivo de texto.")
            return True
        print("❌ Error: Producto no encontrado.")
        return False

    def vaciar_inventario_completo(self):
        """Limpia la lista completa y sobreescribe el archivo vacío."""
        self.lista_productos.clear()
        self.guardar_productos_automatico()
        print("🧹 El inventario y el archivo productos.txt han sido vaciados por completo.")

    def mostrar_ordenados_nombre(self):
        """Muestra todos los productos ordenados alfabéticamente por nombre."""
        if not self.lista_productos:
            print("📭 El inventario está vacío.")
            return
        print("\n--- PRODUCTOS ORDENADOS POR NOMBRE ---")
        ordenados = sorted(self.lista_productos, key=lambda p: p.nombre.lower())
        for p in ordenados:
            print(p)

    def mostrar_ordenados_categoria(self):
        """Muestra todos los productos ordenados por categoría."""
        if not self.lista_productos:
            print("📭 El inventario está vacío.")
            return
        print("\n--- PRODUCTOS ORDENADOS POR CATEGORÍA ---")
        ordenados = sorted(self.lista_productos, key=lambda p: p.categoria.lower())
        for p in ordenados:
            print(p)

    def generar_reporte_general(self):
        """Muestra un resumen general con estadísticas avanzadas y estampa de tiempo."""
        if not self.lista_productos:
            print("📭 El inventario está vacío. No se puede generar un resumen.")
            return

        # Mostrar la fecha y hora en el reporte
        ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print("\n==================================================")
        print(f"📊 RESUMEN GENERAL DEL INVENTARIO")
        print(f"FECHA Y HORA DE EMISIÓN: {ahora}")
        print("==================================================")
        
        # 1. Mostrar el número total de productos registrados
        total_productos = len(self.lista_productos)
        print(f"-> Número total de tipos de productos: {total_productos}")

        # 2. Mostrar el valor total del inventario
        valor_total = sum(p.obtener_valor_total() for p in self.lista_productos)
        print(f"-> Valor total monetario del inventario: ${valor_total:.2f}")

        # 3. Mostrar el producto con mayor y menor precio
        prod_max_precio = max(self.lista_productos, key=lambda p: p.precio)
        prod_min_precio = min(self.lista_productos, key=lambda p: p.precio)
        print(f"-> Producto con MAYOR precio: {prod_max_precio.nombre} (${prod_max_precio.precio:.2f})")
        print(f"-> Producto con MENOR precio: {prod_min_precio.nombre} (${prod_min_precio.precio:.2f})")

        # 4. Mostrar el producto con mayor y menor cantidad disponible
        prod_max_cant = max(self.lista_productos, key=lambda p: p.cantidad)
        prod_min_cant = min(self.lista_productos, key=lambda p: p.cantidad)
        print(f"-> Mayor cantidad disponible: {prod_max_cant.nombre} ({prod_max_cant.cantidad} uds)")
        print(f"-> Menor cantidad disponible: {prod_min_cant.nombre} ({prod_min_cant.cantidad} uds)")
        print("==================================================")


# ------------------------------------------------------------------------------
# 3. FUNCIONES DE CAPTURA Y VALIDACIÓN DE DATOS
# ------------------------------------------------------------------------------
def solicitar_campo_no_vacio(mensaje):
    """Verifica que el usuario no deje campos vacíos."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("❌ Error: Este dato es obligatorio. No dejes campos vacíos.")

def solicitar_entero_positivo(mensaje):
    """Evita el registro de cantidades negativas y letras erróneas."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            print("❌ Error: La cantidad no puede ser un número negativo.")
        except ValueError:
            print("❌ Error: Debes ingresar un número entero válido.")

def solicitar_float_positivo(mensaje):
    """Evita el registro de precios negativos y letras erróneas."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor >= 0:
                return valor
            print("❌ Error: El precio no puede ser un número negativo.")
        except ValueError:
            print("❌ Error: Debes ingresar un número decimal válido.")


# ------------------------------------------------------------------------------
# 4. MENÚ INTERACTIVO Y DISPARADOR
# ------------------------------------------------------------------------------
def mostrar_menu_principal():
    print("\n===== SISTEMA DE INVENTARIO HOSPITALARIO =====")
    print("1. Registrar nuevo producto")
    print("2. Mostrar productos ordenados por Nombre")
    print("3. Mostrar productos ordenados por Categoría")
    print("4. Buscar producto (Por Código o por Nombre)")
    print("5. Actualizar un único dato específico")
    print("6. Eliminar un producto (Requiere confirmación)")
    print("7. Control de stock (Entrada / Salida)")
    print("8. Generar Reporte General (Resumen con Fecha/Hora)")
    print("9. VACIAR COMPLETAMENTE EL INVENTARIO ⚠️")
    print("0. Salir de la aplicación")
    print("==============================================")

def ejecutar_sistema():
    inventario = Inventario()

    while True:
        mostrar_menu_principal()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("\n--- Registrar Nuevo Producto ---")
            cod = solicitar_campo_no_vacio("Código: ")
            nom = solicitar_campo_no_vacio("Nombre: ")
            cat = solicitar_campo_no_vacio("Categoría: ")
            cant = solicitar_entero_positivo("Cantidad inicial: ")
            prec = solicitar_float_positivo("Precio unitario ($): ")
            fecha = solicitar_campo_no_vacio("Fecha de vencimiento (AAAA-MM): ")
            inventario.registrar_producto(cod, nom, cat, cant, prec, fecha)

        elif opcion == "2":
            inventario.mostrar_ordenados_nombre()

        elif opcion == "3":
            inventario.mostrar_ordenados_categoria()

        elif opcion == "4":
            print("\n--- Métodos de Búsqueda ---")
            print("1. Buscar por código")
            print("2. Buscar por nombre")
            sub_opc = input("Seleccione una opción: ").strip()
            
            if sub_opc == "1":
                cod = solicitar_campo_no_vacio("Ingrese el código: ")
                p = inventario.buscar_por_codigo(cod)
                print(f"\n📌 Producto encontrado:\n{p}" if p else "❌ No se encontró ningún producto con ese código.")
            elif sub_opc == "2":
                nom = solicitar_campo_no_vacio("Ingrese el nombre a buscar: ")
                resultados = inventario.buscar_por_nombre(nom)
                if resultados:
                    print(f"\n📌 Coincidencias encontradas ({len(resultados)}):")
                    for item in resultados:
                        print(item)
                else:
                    print("❌ No se encontraron productos con ese nombre.")
            else:
                print("❌ Opción inválida.")

        elif opcion == "5":
            print("\n--- Actualizar Dato Específico ---")
            cod = solicitar_campo_no_vacio("Ingrese el código del producto: ")
            p = inventario.buscar_por_codigo(cod)
            if p:
                print(f"\nProducto: {p.nombre}")
                print("¿Qué dato específico desea actualizar sin modificar todo?")
                print("1. Nombre | 2. Categoría | 3. Precio | 4. Fecha Vencimiento")
                sel = input("Seleccione una opción: ").strip()
                
                # Modificación selectiva de un solo atributo
                if sel == "1":
                    p.nombre = solicitar_campo_no_vacio(f"Nuevo nombre [{p.nombre}]: ")
                    print("✅ Nombre actualizado.")
                elif sel == "2":
                    p.categoria = solicitar_campo_no_vacio(f"Nueva categoría [{p.categoria}]: ")
                    print("✅ Categoría actualizada.")
                elif sel == "3":
                    p.precio = solicitar_float_positivo(f"Nuevo precio [{p.precio}]: ")
                    print("✅ Precio actualizado.")
                elif sel == "4":
                    p.fecha_vencimiento = solicitar_campo_no_vacio(f"Nueva fecha [{p.fecha_vencimiento}]: ")
                    print("✅ Fecha de vencimiento actualizada.")
                else:
                    print("❌ Opción inválida. No se realizaron cambios.")
                
                # Guardamos los cambios en el archivo de texto tras la modificación
                inventario.guardar_productos_automatico()
            else:
                print("❌ El código ingresado no existe en el sistema.")

        elif opcion == "6":
            print("\n--- Eliminar Producto ---")
            cod = solicitar_campo_no_vacio("Ingrese el código del producto a eliminar: ")
            p = inventario.buscar_por_codigo(cod)
            if p:
                # Confirmar antes de eliminar un producto
                confirmar = input(f"⚠️ ¿Está seguro de eliminar '{p.nombre}'? (s/n): ").strip().lower()
                if confirmar == 's':
                    inventario.eliminar_producto(cod)
                else:
                    print("❌ Eliminación cancelada.")
            else:
                print("❌ Producto no encontrado.")

        elif opcion == "7":
            print("\n--- Control de Stock (Entradas y Salidas) ---")
            cod = solicitar_campo_no_vacio("Ingrese el código del producto: ")
            p = inventario.buscar_por_codigo(cod)
            if p:
                tipo = input("Seleccione (1) Entrada / (2) Salida: ").strip()
                cant = solicitar_entero_positivo("Cantidad de unidades: ")
                
                if tipo == "1":
                    p.cantidad += cant
                    print(f"✅ Entrada procesada. Nuevo stock de {p.nombre}: {p.cantidad}")
                    inventario.guardar_productos_automatico()
                elif tipo == "2":
                    # Validar que no se pueda retirar una cantidad mayor al stock disponible
                    if cant <= p.cantidad:
                        p.cantidad -= cant
                        print(f"✅ Salida procesada. Nuevo stock de {p.nombre}: {p.cantidad}")
                        inventario.guardar_productos_automatico()
                    else:
                        print(f"❌ Error: Stock insuficiente. No puedes retirar más de las {p.cantidad} unidades disponibles.")
                else:
                    print("❌ Opción inválida.")
            else:
                print("❌ Producto no encontrado.")

        elif opcion == "8":
            inventario.generar_reporte_general()

        elif opcion == "9":
            print("\n⚠️ ALERTA CRÍTICA: Esta acción eliminará permanentemente todos los datos de la lista y del archivo.")
            confirmar = input("¿Está completamente seguro de vaciar el inventario? (s/n): ").strip().lower()
            if confirmar == 's':
                inventario.vaciar_inventario_completo()
            else:
                print("❌ Operación de vaciado cancelada.")

        elif opcion == "0":
            print("\n👋 Saliendo del sistema hospitalario. ¡Hasta luego!")
            break
        else:
            print("❌ Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    ejecutar_sistema()