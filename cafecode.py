"""
Programa: cafecode.py
Proyecto: CaféCode · sistema de la tostadora de café
Autor: Santiago Corrales García · Ficha 3601599
Fecha: 2026-12-13
Versión: 1.0
Descripción: Programa para registrar ventas de café, clasificar lotes y administrar
el inventario de una tostadora. También permite consultar precios y el resumen del día.
"""

# CaféCode v1.0

# ---------------------------------------------------------------------
# 1. CONSTANTES
# ---------------------------------------------------------------------
NOMBRE_TOSTADORA = "CaféCode · Tostadora de Café"
ANCHO = 40
ANCHO_TABLA = 60

# Ventas (semana 2)
PRECIO_LIBRA_ESPECIAL = 38000     # pesos por libra
PRECIO_LIBRA_TRADICIONAL = 26000
PORCENTAJE_DESCUENTO = 0.05       # descuento de temporada: 5 %
LIBRAS_TABLA = 5                  # filas de la tabla de precios

# Clasificación (semana 3)
PUNTAJE_MINIMO = 0
PUNTAJE_MAXIMO = 100
PUNTAJE_EXCEPCIONAL = 90
PUNTAJE_EXCELENTE = 85
PUNTAJE_ESPECIAL = 80
HUMEDAD_MINIMA = 10.0
HUMEDAD_MAXIMA = 12.0
HUMEDAD_POSIBLE = 100.0
PRECIO_EXCEPCIONAL = 52000
PRECIO_EXCELENTE = 45000
PRECIO_ESPECIAL = 38000
PRECIO_COMERCIAL = 26000

# PARTE B.1 · Crea la TUPLA ORIGENES con estos cinco municipios, en este
# orden: Chinchiná, Neira, Villamaría, Palestina, Aguadas.
# ¿Por qué tupla y no lista? Porque los orígenes no cambian mientras
# el programa funciona.
ORIGENES = ("Chinchiná", "Neira", "Villamaría", "Palestina", "Aguadas")

# ---------------------------------------------------------------------
# 2. INVENTARIO Y VENTAS
# ---------------------------------------------------------------------
inventario = [
    {"codigo": "L-01", "origen": "Chinchiná", "kilos": 120.0,
     "puntaje": 86.5, "humedad": 11.2, "categoria": "Excelente",
     "precio_libra": 45000, "estado": "Apto para tostión"},
    {"codigo": "L-02", "origen": "Neira", "kilos": 85.0,
     "puntaje": 82.0, "humedad": 10.8,
     "categoria": "Muy bueno (especial)", "precio_libra": 38000,
     "estado": "Apto para tostión"},
    {"codigo": "L-03", "origen": "Villamaría", "kilos": 60.0,
     "puntaje": 78.5, "humedad": 12.4, "categoria": "Comercial",
     "precio_libra": 26000,
     "estado": "Muy húmedo: más secado"}
]
ventas = []      # cada venta será un diccionario: cliente, libras, total

# ---------------------------------------------------------------------
# 3. MENÚ PRINCIPAL (opciones nuevas: 2, 3, 4, 5 y 7)
# ---------------------------------------------------------------------
opcion = ""
while opcion != "0":
    print()
    print("=" * ANCHO)
    print(f"{NOMBRE_TOSTADORA:^{ANCHO}}")
    print("=" * ANCHO)
    print("1. Registrar venta")
    print("2. Registrar lote")
    print("3. Ver inventario")
    print("4. Buscar lote")
    print("5. Retirar lote")
    print("6. Tabla de precios")
    print("7. Resumen del día")
    print("0. Salir")
    opcion = input("Elige una opción: ").strip()

    match opcion:
        case "1":
            # ---------- REGISTRAR VENTA (base v0.4) ----------
            nombre_cliente = input("Nombre del cliente: ").strip()
            while nombre_cliente == "":
                print("  Error: el nombre no puede estar vacío.")
                nombre_cliente = input("Nombre del cliente: ").strip()

            texto = input("Libras de café especial: ").strip()
            texto = texto.replace(",", ".")
            while not texto.replace(".", "", 1).isdigit():
                print("  Error: escribe un número positivo, ej. 2,5.")
                texto = input("Libras de café especial: ").strip()
                texto = texto.replace(",", ".")
            libras_especial = float(texto)

            texto = input("Libras de café tradicional: ").strip()
            texto = texto.replace(",", ".")
            while not texto.replace(".", "", 1).isdigit():
                print("  Error: escribe un número positivo, ej. 2,5.")
                texto = input("Libras de café tradicional: ").strip()
                texto = texto.replace(",", ".")
            libras_tradicional = float(texto)

            libras_venta = libras_especial + libras_tradicional
            if libras_venta == 0:
                print("La venta no tiene café. No se registró.")
                continue

            valor_especial = libras_especial * PRECIO_LIBRA_ESPECIAL
            valor_tradicional = libras_tradicional * PRECIO_LIBRA_TRADICIONAL
            subtotal = valor_especial + valor_tradicional
            descuento = subtotal * PORCENTAJE_DESCUENTO
            total = subtotal - descuento

            # PARTE C · Guarda la venta en la lista: crea el diccionario
            # venta con las claves "cliente", "libras" y "total", y
            # agrégalo a ventas con .append(). Ya no hacen falta los
            # acumuladores de la v0.4: la lista recuerda cada venta.
            venta = {"cliente": nombre_cliente, "libras": libras_venta, "total": total}
            ventas.append(venta)

            total_txt = f"${total:,.0f}".replace(",", ".")
            print("-" * ANCHO)
            print(f"{'Cliente:':<16}{nombre_cliente}")
            print(f"{'Libras:':<16}" + f"{libras_venta:.1f}".replace(".", ","))
            print(f"{'Total a pagar:':<16}{total_txt}")
            print(f"Venta n.° {len(ventas)} registrada.")

        case "2":
            # Registrar un lote nuevo y validar sus datos.
            while True:
                codigo_lote = input("Código del lote: ").strip().upper()
                codigos = [lote["codigo"] for lote in inventario]
                if codigo_lote == "":
                    print("  Error: el código no puede estar vacío.")
                    continue
                if codigo_lote in codigos:
                    print("  Error: ya existe un lote con ese código.")
                    continue
                break

            print("Orígenes disponibles:")
            for i in range(len(ORIGENES)):
                print(f"  {i + 1}. {ORIGENES[i]}")
            while True:
                texto = input("Elige el número del origen: ").strip()
                if texto.isdigit() and 1 <= int(texto) <= len(ORIGENES):
                    origen = ORIGENES[int(texto) - 1]
                    break
                print("  Error: elige un número de 1 a 5.")

            while True:
                texto = input("Kilos del lote: ").strip().replace(",", ".")
                if not texto.replace(".", "", 1).isdigit():
                    print("  Error: los kilos son un número, ej. 12,5.")
                    continue
                kilos = float(texto)
                if kilos > 0:
                    break
                print("  Error: el lote debe tener más de 0 kilos.")

            while True:
                texto = input("Puntaje de catación (0 a 100): ").strip().replace(",", ".")
                if not texto.replace(".", "", 1).isdigit():
                    print("  Error: el puntaje es un número, ej. 86,5.")
                    continue
                puntaje = float(texto)
                if PUNTAJE_MINIMO <= puntaje <= PUNTAJE_MAXIMO:
                    break
                print("  Error: el puntaje debe estar entre 0 y 100.")

            while True:
                texto = input("Humedad del grano (%): ").strip().replace(",", ".")
                if not texto.replace(".", "", 1).isdigit():
                    print("  Error: la humedad es un número, ej. 11,2.")
                    continue
                humedad = float(texto)
                if humedad <= HUMEDAD_POSIBLE:
                    break
                print("  Error: la humedad no puede pasar de 100 %.")

            if puntaje >= PUNTAJE_EXCEPCIONAL:
                categoria, precio_libra = "Excepcional", PRECIO_EXCEPCIONAL
            elif puntaje >= PUNTAJE_EXCELENTE:
                categoria, precio_libra = "Excelente", PRECIO_EXCELENTE
            elif puntaje >= PUNTAJE_ESPECIAL:
                categoria, precio_libra = "Muy bueno (especial)", PRECIO_ESPECIAL
            else:
                categoria, precio_libra = "Comercial", PRECIO_COMERCIAL

            if HUMEDAD_MINIMA <= humedad <= HUMEDAD_MAXIMA:
                estado_humedad = "Apto para tostión"
            elif humedad < HUMEDAD_MINIMA:
                estado_humedad = "Muy seco: revisar bodega"
            else:
                estado_humedad = "Muy húmedo: más secado"

            lote = {"codigo": codigo_lote, "origen": origen, "kilos": kilos,
                    "puntaje": puntaje, "humedad": humedad, "categoria": categoria,
                    "precio_libra": precio_libra, "estado": estado_humedad}
            inventario.append(lote)
            print("-" * ANCHO)
            print(f"{'Lote:':<16}{codigo_lote}")
            print(f"{'Categoría:':<16}{categoria}")
            print(f"{'Precio por lb:':<16}${precio_libra:,.0f}".replace(",", "."))
            print(f"{'Estado:':<16}{estado_humedad}")
            print(f"Lote agregado. Lotes en inventario: {len(inventario)}")

        case "3":
            # ---------- PARTE E · VER INVENTARIO ----------
            # Si la lista está vacía: «El inventario está vacío.»
            # Si no: encabezado, una fila por lote con for (lote["codigo"],
            # lote["origen"], kilos, puntaje y categoría), una línea de
            # guiones y «N lotes · X kg». Suma los kilos con
            # sum([lote["kilos"] for lote in inventario]). Encabezado:
            #   print(f"{'Código':<8}{'Origen':<12}{'Kilos':>8}"
            #         f"{'Puntaje':>9}  {'Categoría'}")
            if len(inventario) == 0:
                print("El inventario está vacío.")
            else:
                print(f"{'Código':<8}{'Origen':<12}{'Kilos':>8}{'Puntaje':>9}  {'Categoría'}")
                for lote in inventario:
                    print(f"{lote['codigo']:<8}{lote['origen']:<12}{lote['kilos']:>8.1f}{lote['puntaje']:>9.1f}  {lote['categoria']}")
                total_kilos = sum([lote["kilos"] for lote in inventario])
                print("-" * ANCHO_TABLA)
                print(f"{len(inventario)} lotes · {total_kilos:.1f} kg".replace(".", ","))

        case "4":
            # ---------- PARTE F · BUSCAR LOTE ----------
            # Pide el código (.strip().upper()). Empieza con
            # encontrado = None, recorre el inventario con for y, cuando
            # lote["codigo"] sea igual, guarda el lote en encontrado y
            # usa break. Si encontrado is None: «No existe un lote con el
            # código X.» Si no: muestra la ficha completa del lote.
            codigo_buscar = input("Código del lote que desea buscar: ").strip().upper()
            encontrado = None
            for lote in inventario:
                if lote["codigo"] == codigo_buscar:
                    encontrado = lote
                    break
            if encontrado is None:
                print(f"No existe un lote con el código {codigo_buscar}.")
            else:
                print("-" * ANCHO)
                print(f"{'Lote:':<16}{encontrado['codigo']}")
                print(f"{'Origen:':<16}{encontrado['origen']}")
                print(f"{'Kilos:':<16}{encontrado['kilos']:.1f}")
                print(f"{'Puntaje SCA:':<16}{encontrado['puntaje']:.1f}")
                print(f"{'Humedad:':<16}{encontrado['humedad']:.1f} %")
                print(f"{'Categoría:':<16}{encontrado['categoria']}")
                print(f"{'Precio por lb:':<16}${encontrado['precio_libra']:,.0f}".replace(",", "."))
                print(f"{'Estado:':<16}{encontrado['estado']}")

        case "5":
            # ---------- PARTE G · RETIRAR LOTE ----------
            # Busca igual que en la opción 4. Si lo encuentras, quítalo
            # con inventario.remove(encontrado) y muestra «Lote X
            # retirado. Lotes en inventario: N».
            codigo_buscar = input("Código del lote que desea retirar: ").strip().upper()
            encontrado = None
            for lote in inventario:
                if lote["codigo"] == codigo_buscar:
                    encontrado = lote
                    break
            if encontrado is None:
                print(f"No existe un lote con el código {codigo_buscar}.")
            else:
                inventario.remove(encontrado)
                print(f"Lote {codigo_buscar} retirado. Lotes en inventario: {len(inventario)}")

        case "6":
            # ---------- TABLA DE PRECIOS (base v0.4) ----------
            print("-" * ANCHO)
            print(f"{'Libras':<8}{'Especial':>16}{'Tradicional':>16}")
            for libras in range(1, LIBRAS_TABLA + 1):
                especial = libras * PRECIO_LIBRA_ESPECIAL
                tradicional = libras * PRECIO_LIBRA_TRADICIONAL
                especial_txt = f"${especial:,.0f}".replace(",", ".")
                tradicional_txt = f"${tradicional:,.0f}".replace(",", ".")
                print(f"{libras:<8}{especial_txt:>16}{tradicional_txt:>16}")

        case "7":
            # ---------- PARTE H · RESUMEN DEL DÍA ----------
            # VENTAS: si no hay, «Todavía no hay ventas hoy.» Si hay:
            #   Ventas (len), Libras vendidas y Total vendido (sum con
            #   comprensión), Venta promedio y Venta más alta (max).
            # INVENTARIO: si está vacío, «El inventario está vacío.» Si no:
            #   Lotes, Kilos, Lotes especiales (comprensión con if) y
            #   Orígenes sin repetir con un set:
            #   origenes = set([lote["origen"] for lote in inventario])
            #   print(f"{'Orígenes:':<20}{', '.join(sorted(origenes))}")
            if len(ventas) == 0:
                print("Todavía no hay ventas hoy.")
            else:
                total_libras = sum([venta["libras"] for venta in ventas])
                total_ventas = sum([venta["total"] for venta in ventas])
                venta_promedio = total_ventas / len(ventas)
                venta_mas_alta = max([venta["total"] for venta in ventas])
                print(f"{'Ventas:':<20}{len(ventas)}")
                print(f"{'Libras vendidas:':<20}{total_libras:.1f}".replace(".", ","))
                print(f"{'Total vendido:':<20}${total_ventas:,.0f}".replace(",", "."))
                print(f"{'Venta promedio:':<20}${venta_promedio:,.0f}".replace(",", "."))
                print(f"{'Venta más alta:':<20}${venta_mas_alta:,.0f}".replace(",", "."))

            if len(inventario) == 0:
                print("El inventario está vacío.")
            else:
                kilos_inventario = sum([lote["kilos"] for lote in inventario])
                especiales = len([lote for lote in inventario if lote["puntaje"] >= PUNTAJE_ESPECIAL])
                origenes = set([lote["origen"] for lote in inventario])
                print(f"{'Lotes:':<20}{len(inventario)}")
                print(f"{'Kilos:':<20}{kilos_inventario:.1f}")
                print(f"{'Lotes especiales:':<20}{especiales}")
                print(f"{'Orígenes:':<20}{', '.join(sorted(origenes))}")

        case "0":
            print("Cerrando CaféCode...")

        case _:
            print("Opción no válida. Elige un número del menú.")

# ---------------------------------------------------------------------
# 4. CIERRE · PARTE H (se ejecuta una sola vez, al salir del ciclo)
# Calcula total_dia sumando el "total" de cada venta de la lista y
# muestra «Ventas del día: N · Total: $X» y «¡Hasta pronto!»
# ---------------------------------------------------------------------
total_dia = sum([venta["total"] for venta in ventas])
total_txt = f"${total_dia:,.0f}".replace(",", ".")
print(f"Ventas del día: {len(ventas)} · Total: {total_txt}")
print("¡Hasta pronto!")
