import json
import os

RUTA_SALIDA = os.path.join(os.getcwd(), "prueba_100x2000.json")


def generar_json_prueba(num_dicts=100, datos_por_dict=2000):
    data = {}
    for d_idx in range(1, num_dicts + 1):
        nombre_dict = f"dict_{d_idx:03d}"
        subdict = {
            f"dato_{d_idx:03d}_{i:04d}": i
            for i in range(1, datos_por_dict + 1)
        }
        data[nombre_dict] = subdict

    with open(RUTA_SALIDA, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)

    print(f"Generado: {RUTA_SALIDA} ({num_dicts} dicts x {datos_por_dict} datos)")


if __name__ == "__main__":
    generar_json_prueba()
