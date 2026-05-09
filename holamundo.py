import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

#  VALIDACIONES DE ENTRADA#  


def leer_float(mensaje, positivo=False, no_cero=False):
    """
    Lee un numero flotante del usuario con validaciones.
    - positivo : solo acepta valores estrictamente mayores que 0
    - no_cero  : acepta cualquier valor excepto exactamente 0
    """
    while True:
        try:
            valor = float(input(mensaje))
            if positivo and valor <= 0:
                print("  ERROR: el valor debe ser mayor que 0 (no se acepta 0 ni negativos).")
                continue
            if no_cero and valor == 0:
                print("  ERROR: el valor no puede ser 0 (puede ser negativo o positivo).")
                continue
            return valor
        except ValueError:
            print("  ERROR: ingrese un numero valido (ej: 25, 3.5, -1.2).")

def leer_int_menu(mensaje, minimo, maximo):
    """Lee un entero dentro del rango [minimo, maximo]."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor < minimo or valor > maximo:
                print(f"  ERROR: ingrese una opcion entre {minimo} y {maximo}.")
                continue
            return valor
        except ValueError:
            print("  ERROR: ingrese un numero entero valido.")
            
#  ANIMACION: dibuja la curva punto a punto


def animar(t, y, titulo, xlabel, ylabel, color="royalblue"):
    """
    Muestra la grafica dibujandose progresivamente punto a punto.
    Cada frame agrega un punto mas a la linea.
    """
    fig, ax = plt.subplots()
    ax.set_xlim(t[0], t[-1])
    ax.set_ylim(min(y) * 0.95 - 1, max(y) * 1.05 + 1)
    ax.set_title(titulo)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True)

    linea,  = ax.plot([], [], color=color, linewidth=2)
    punto,  = ax.plot([], [], "o", color="red", markersize=5)

    # Texto que muestra el valor actual en el extremo derecho
    texto = ax.text(0.02, 0.95, "", transform=ax.transAxes,
                    fontsize=9, verticalalignment="top",
                    bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.5))

    def init():
        linea.set_data([], [])
        punto.set_data([], [])
        texto.set_text("")
        return linea, punto, texto

    def actualizar(frame):
        x_data = t[:frame + 1]
        y_data = y[:frame + 1]
        linea.set_data(x_data, y_data)
        punto.set_data([t[frame]], [y[frame]])
        texto.set_text(f"t = {t[frame]:.2f}   val = {y[frame]:.4f}")
        return linea, punto, texto

    # interval en ms entre frames; 100 puntos en ~3 segundos = 30ms cada uno
    ani = animation.FuncAnimation(
        fig, actualizar,
        frames=len(t),
        init_func=init,
        interval=30,
        blit=True,
        repeat=False
    )

    plt.tight_layout()
    plt.show()

#  MODELOS

def enfriamiento():
    print("\n--- Enfriamiento de Newton ---")
    print("  - Temperatura inicial  : cualquier valor")
    print("  - Temperatura ambiente : cualquier valor")
    print("  - Constante k          : debe ser mayor que 0")
    print("  - Duracion             : debe ser mayor que 0")
    print()

    t_max = leer_float("  Duracion de la simulacion (unidades de tiempo > 0): ", positivo=True)
    T0    = leer_float("  Temperatura inicial (T0): ")
    Ta    = leer_float("  Temperatura ambiente (Ta): ")
    k     = leer_float("  Constante de enfriamiento (k > 0): ", positivo=True)

    t = np.linspace(0, t_max, 100)
    T = Ta + (T0 - Ta) * np.exp(-k * t)

    print(f"\n  Duracion simulada   : {t_max} unidades")
    print(f"  Temperatura inicial : {T0:.4f}")
    print(f"  Temperatura final   : {T[-1]:.4f}")

    animar(t, T,
           titulo="Enfriamiento de Newton",
           xlabel=f"Tiempo (0 a {t_max} unidades)",
           ylabel="Temperatura",
           color="tomato")


def crecimiento():
    print("\n--- Crecimiento / Decaimiento Exponencial ---")
    print("  - Poblacion inicial (P0) : debe ser mayor que 0")
    print("  - Tasa k                 : puede ser negativo o positivo, pero no 0")
    print("  - Duracion               : debe ser mayor que 0")
    print()

    t_max = leer_float("  Duracion de la simulacion (unidades de tiempo > 0): ", positivo=True)
    P0    = leer_float("  Poblacion inicial (P0 > 0): ", positivo=True)
    k     = leer_float("  Tasa k (negativo = decaimiento, positivo = crecimiento, != 0): ", no_cero=True)

    t = np.linspace(0, t_max, 100)
    P = P0 * np.exp(k * t)

    print(f"\n  Duracion simulada  : {t_max} unidades")
    print(f"  Poblacion inicial  : {P0:.4f}")
    print(f"  Poblacion final    : {P[-1]:.4f}")

    animar(t, P,
           titulo="Crecimiento / Decaimiento Exponencial",
           xlabel=f"Tiempo (0 a {t_max} unidades)",
           ylabel="Poblacion",
           color="mediumseagreen")


def mezclas():
    print("\n--- Modelo de Mezclas ---")
    print("  - Cantidad inicial : debe ser mayor o igual a 0")
    print("  - Tasa de entrada  : debe ser mayor o igual a 0")
    print("  - Tasa de salida   : debe ser mayor o igual a 0")
    print("  - Duracion         : debe ser mayor que 0")
    print()

    t_max   = leer_float("  Duracion de la simulacion (unidades de tiempo > 0): ", positivo=True)
    Q0      = leer_float("  Cantidad inicial (Q0 >= 0): ")
    entrada = leer_float("  Tasa de entrada  (>= 0):   ")
    salida  = leer_float("  Tasa de salida   (>= 0):   ")

    if entrada == salida:
        print("  Aviso: entrada == salida, la cantidad se mantiene constante.")

    if Q0 < 0:
        print("  ERROR: la cantidad inicial no puede ser negativa.")
        return

    if entrada < 0 or salida < 0:
        print("  ERROR: las tasas no pueden ser negativas.")
        return

    t = np.linspace(0, t_max, 100)
    Q = Q0 + (entrada - salida) * t
    Q = np.maximum(Q, 0)

    print(f"\n  Duracion simulada : {t_max} unidades")
    print(f"  Cantidad inicial  : {Q0:.4f}")
    print(f"  Cantidad final    : {Q[-1]:.4f}")

    animar(t, Q,
           titulo="Modelo de Mezclas",
           xlabel=f"Tiempo (0 a {t_max} unidades)",
           ylabel="Cantidad",
           color="mediumpurple")

#  MENU

def menu():
    while True:
        print("\n========== MENU ==========")
        print("  1. Enfriamiento de Newton")
        print("  2. Crecimiento / Decaimiento")
        print("  3. Mezclas")
        print("  4. Salir")
        print("==========================")

        op = leer_int_menu("Opcion: ", 1, 4)

        if op == 1:
            enfriamiento()
        elif op == 2:
            crecimiento()
        elif op == 3:
            mezclas()
        elif op == 4:
            print("Saliendo...")
            break

menu()