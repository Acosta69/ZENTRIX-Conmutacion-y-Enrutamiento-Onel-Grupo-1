#!/usr/bin/env python3
"""
respaldo_zentrix.py - Automatizacion de red Zentrix (Modulo 14 ENSA)

Consulta y respalda los equipos de red por SSHv2 (autenticacion RADIUS con respaldo local).
Solo usa la libreria estandar de Python y el cliente ssh del sistema: no hay que instalar nada.

Ejecutar desde una PC de la VLAN de TI (por ejemplo PC-HQ-TI), porque el acceso VTY solo se
permite desde TI y Gestion:

    python3 respaldo_zentrix.py --usuario justin
    python3 respaldo_zentrix.py --usuario justin --solo-consulta
    python3 respaldo_zentrix.py --usuario justin --equipos R-HQ DSW1-HQ

Salida: carpeta respaldos/AAAAMMDD_HHMM/ con un .txt por equipo y un resumen.csv
"""
import argparse, csv, datetime, getpass, os, shlex, stat, subprocess, sys, tempfile

EQUIPOS = {
    "R-HQ": "172.12.63.1", "R-STI": "172.12.31.129", "R-ROM": "172.12.9.161",
    "DSW1-HQ": "172.12.57.66", "DSW2-HQ": "172.12.57.67",
    "DSW1-STI": "172.12.31.2", "DSW2-STI": "172.12.31.3",
    "ASW-A1": "172.12.57.68", "ASW-A2": "172.12.57.69", "ASW-A3": "172.12.57.70",
    "ASW-A4": "172.12.57.71", "ASW-A5": "172.12.57.72", "ASW-A6": "172.12.57.73",
    "SW-DC1": "172.12.57.74", "SW-DC2": "172.12.57.75",
    "ASW-STI1": "172.12.31.4", "ASW-STI2": "172.12.31.5", "ASW-STI3": "172.12.31.6", "ASW-STI4": "172.12.31.7",
    "SW1-ROM": "172.12.9.162", "SW2-ROM": "172.12.9.163",
}

CONSULTAS = [
    "show clock",
    "show version | include uptime",
    "show ip interface brief",
    "show cdp neighbors",
]
RESPALDO = ["show running-config"]

OPCIONES_SSH = [
    "-o", "StrictHostKeyChecking=no", "-o", "UserKnownHostsFile=/dev/null",
    "-o", "ConnectTimeout=10", "-o", "NumberOfPasswordPrompts=1",
    "-o", "PreferredAuthentications=password,keyboard-interactive",
    "-o", "KexAlgorithms=+diffie-hellman-group14-sha1,diffie-hellman-group-exchange-sha1",
    "-o", "HostKeyAlgorithms=+ssh-rsa",
    "-o", "Ciphers=+aes128-cbc,aes256-cbc,aes128-ctr,aes256-ctr",
]


def crear_askpass(clave):
    """ssh pide la clave a este pequeno script (evita instalar sshpass o paramiko)."""
    fd, ruta = tempfile.mkstemp(prefix="askpass_", suffix=".sh")
    with os.fdopen(fd, "w") as f:
        f.write("#!/bin/sh\necho " + shlex.quote(clave) + "\n")
    os.chmod(ruta, stat.S_IRWXU)
    return ruta


def ejecutar(usuario, ip, comando, askpass, espera=90):
    entorno = os.environ.copy()
    entorno.update({"SSH_ASKPASS": askpass, "SSH_ASKPASS_REQUIRE": "force",
                    "DISPLAY": entorno.get("DISPLAY", ":0")})
    try:
        r = subprocess.run(["ssh", *OPCIONES_SSH, f"{usuario}@{ip}", comando], env=entorno,
                           stdin=subprocess.DEVNULL, capture_output=True, text=True,
                           timeout=espera, start_new_session=True)
    except subprocess.TimeoutExpired:
        return False, "TIEMPO DE ESPERA AGOTADO"
    if r.returncode != 0 and not r.stdout.strip():
        return False, (r.stderr.strip() or "SIN RESPUESTA")
    return True, r.stdout


def main():
    p = argparse.ArgumentParser(description="Consulta y respaldo de equipos Zentrix por SSH")
    p.add_argument("--usuario", required=True, help="usuario RADIUS (o adminlocal)")
    p.add_argument("--equipos", nargs="*", help="nombres de equipos (por defecto, todos)")
    p.add_argument("--solo-consulta", action="store_true", help="no guarda running-config")
    a = p.parse_args()

    lista = a.equipos or list(EQUIPOS)
    desconocidos = [e for e in lista if e not in EQUIPOS]
    if desconocidos:
        sys.exit("Equipos desconocidos: " + ", ".join(desconocidos))

    clave = getpass.getpass(f"Clave de {a.usuario}: ")
    askpass = crear_askpass(clave)
    sello = datetime.datetime.now().strftime("%Y%m%d_%H%M")
    carpeta = os.path.join("respaldos", sello)
    os.makedirs(carpeta, exist_ok=True)
    resumen = []

    try:
        for nombre in lista:
            ip = EQUIPOS[nombre]
            comandos = CONSULTAS + ([] if a.solo_consulta else RESPALDO)
            texto, ok_total = [], True
            for c in comandos:
                ok, salida = ejecutar(a.usuario, ip, c, askpass)
                texto.append(f"\n##### {nombre} ({ip}) > {c}\n{salida}")
                if not ok:
                    ok_total = False
                    break
            with open(os.path.join(carpeta, f"{nombre}.txt"), "w") as f:
                f.write("".join(texto))
            estado = "OK" if ok_total else "FALLO"
            resumen.append([nombre, ip, estado])
            print(f"[{estado:5}] {nombre:10} {ip}")
    finally:
        os.remove(askpass)

    with open(os.path.join(carpeta, "resumen.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["equipo", "ip", "estado"]); w.writerows(resumen)
    ok = sum(1 for r in resumen if r[2] == "OK")
    print(f"\n{ok}/{len(resumen)} equipos respondieron. Resultados en: {carpeta}/")


if __name__ == "__main__":
    main()
