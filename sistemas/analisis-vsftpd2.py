import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/var/log/vsftpd.log")

# Ejemplo de línea típica: [pid 1234] [usuario] FAIL LOGIN: Client "192.168.1.10"
USUARIO_PATTERN = re.compile(r"\[pid \d+\]\s+\[([^\]]+)\]")
IP_PATTERN = re.compile(r'Client\s+"(?:::ffff:)?([^"]+)"')


def analizar_vsftpd(ruta_log: Path) -> None:
    if not ruta_log.exists():
        print(f"No se encontró el archivo: {ruta_log}")
        return

    resumen = Counter()
    ips_fallidas = Counter()
    usuarios_ok = Counter()
    usuarios_fallidos = Counter()  # Nuevo contador para usuarios fallidos

    with ruta_log.open("r", encoding="utf-8", errors="replace") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue

            usuario_match = USUARIO_PATTERN.search(linea)
            ip_match = IP_PATTERN.search(linea)

            usuario = usuario_match.group(1) if usuario_match else "desconocido"
            ip = ip_match.group(1) if ip_match else "sin_ip"

            if "OK LOGIN:" in linea:
                resumen["login_ok"] += 1
                usuarios_ok[usuario] += 1

            elif "FAIL LOGIN:" in linea:
                resumen["login_fail"] += 1
                ips_fallidas[ip] += 1
                usuarios_fallidos[usuario] += 1  # Registramos el usuario fallido

            elif "OK UPLOAD:" in linea:
                resumen["subidas_ok"] += 1

            elif "OK DOWNLOAD:" in linea:
                resumen["descargas_ok"] += 1

    print("=== RESUMEN VSFTPD ===")
    print(f"Logins correctos:    {resumen['login_ok']}")
    print(f"Logins fallidos:     {resumen['login_fail']}")
    print(f"Subidas correctas:   {resumen['subidas_ok']}")
    print(f"Descargas correctas: {resumen['descargas_ok']}\n")

    print("--- Top 5 IPs con logins fallidos ---")
    for ip, total in ips_fallidas.most_common(5):
        print(f"  {ip}: {total}")

    print("\n--- Top 5 usuarios con login fallido ---")
    for usuario, total in usuarios_fallidos.most_common(5):
        print(f"  {usuario}: {total}")

    print("\n--- Top 5 usuarios con login correcto ---")
    for usuario, total in usuarios_ok.most_common(5):
        print(f"  {usuario}: {total}")


if __name__ == "__main__":
    analizar_vsftpd(LOG_PATH)
