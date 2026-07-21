# ======================================================
# Nombre del estudiante: Jonathan Andrey Tellez Pacavaque
# Grupo: 213022A_2202
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# Fase 5 - Evaluación Final POA
# 
# ======================================================

# ======================================================
# 1. MATRIZ DE DATOS INICIALES
# ======================================================

sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 5],
    ["C003", 120, 9],
    ["C004", 200, 7],
    ["C005", 30, 2],
    ["C006", 300, 15],
    ["C007", 90, 1]
]

# ======================================================
# 2. FUNCIÓN PARA CLASIFICAR EL COMPROMISO
# ======================================================

def clasificar_compromiso(duracion, clics):
    # Validación
    if duracion < 0 or clics < 0:
        return "Datos inválidos"
    
    # Reglas de negocio
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# ======================================================
# 3. FUNCIÓN PARA GENERAR EL INFORME
# ======================================================

def generar_informe(matriz_sesiones):
    total_alto = 0
    total_medio = 0
    total_bajo = 0
    total_invalidos = 0
    
    print("=" * 55)
    print("        INFORME DE COMPROMISO DE SESIONES")
    print("=" * 55)
    print(f"{'ID Cliente':<12} {'Duración':<10} {'Clics':<8} {'Clasificación':<15}")
    print("-" * 55)
    
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        clasificacion = clasificar_compromiso(duracion, clics)
        
        print(f"{id_cliente:<12} {duracion:<10} {clics:<8} {clasificacion:<15}")
        
        if clasificacion == "Alto":
            total_alto += 1
        elif clasificacion == "Medio":
            total_medio += 1
        elif clasificacion == "Bajo":
            total_bajo += 1
        else:
            total_invalidos += 1
    
    print("-" * 55)
    print("RESUMEN:")
    print(f"  Sesiones Alto:   {total_alto}")
    print(f"  Sesiones Medio:  {total_medio}")
    print(f"  Sesiones Bajo:   {total_bajo}")
    if total_invalidos > 0:
        print(f"  Datos inválidos: {total_invalidos}")
    print("=" * 55)

# ======================================================
# 4. EJECUCIÓN PRINCIPAL DEL PROGRAMA
# ======================================================

if __name__ == "__main__":
    generar_informe(sesiones)
    
    # ESTA LÍNEA MANTIENE LA VENTANA ABIERTA
    input("\nPresiona ENTER para salir...")