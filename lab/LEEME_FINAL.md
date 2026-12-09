# Zentrix - Configuracion FINAL (leer primero)

## 1. Que contiene cada archivo

| Archivo | Para que |
|---|---|
| `FINAL_fase1_base.zip` | 22 equipos: capa 2 + capa 3 (VLAN, troncales, EtherChannel, STP, SVI, HSRP, DHCP, OSPF, NAT, R-ISP) |
| `FINAL_fase2_wan_seguridad.zip` | 22 equipos: SSH, AAA/RADIUS, banner, NTP, Syslog, SNMP, TFTP y GRE sobre IPsec |
| `FINAL_fase3_acl_l2_qos.zip` | 21 equipos: port-security, DHCP snooping, DAI, ACL y QoS (**hacerla al final**) |
| `FINAL_servidores_linux.txt` | Los 6 servidores y el script de Python (seccion 7) |
| `FINAL_respaldo_zentrix.py` | El script de automatizacion suelto (para PC-HQ-TI) |

Cada equipo tiene UN archivo por fase, con el mismo nombre (por ejemplo `06_DSW2-HQ.txt`). Cada archivo esta partido en BLOQUES de maximo ~30 lineas y termina con los comandos de VERIFICAR.

## 2. Como pegar (esto evita el problema de lineas perdidas)

1. Abrir la consola del equipo (telnet de MobaXterm es mas fiable que la ventana del navegador).
2. Pegar UN bloque, esperar a que vuelva el prompt, pegar el siguiente. Los bloques estan marcados con `! ===== BLOQUE n de N =====`.
3. El bloque de `crypto key generate rsa` tarda 30-60 segundos: esperar el prompt.
4. Al final: `end` y `copy running-config startup-config` (Enter si pide nombre).
5. Pegar los comandos de VERIFICAR y comprobar contra el punto de control de la seccion 4.
6. Si un bloque falla, se puede volver a pegar: todos son repetibles.

## 3. Orden de carga (fase por fase, en TODOS los equipos antes de pasar a la siguiente)

FASE 1: primero los 18 switches y los 4 routers, y al final los 4 DSW (los DSW ya traen la capa 3).
FASE 2: primero R-HQ, R-STI y R-ROM (levantan los tuneles), despues los DSW y los switches.
SERVIDORES: despues de la fase 2 (el RADIUS debe existir antes de usar `justin`).
FASE 3: SOLO cuando todo lo anterior este verificado.

## 4. Puntos de control (no avanzar si no se cumplen)

| Despues de | Equipo | Comando | Debe verse |
|---|---|---|---|
| Fase 1 | DSW1-HQ y DSW2-HQ | `show etherchannel summary` | `Po1(SU)` con `Et0/1(P)` y `Et0/2(P)` |
| | DSW1-HQ y DSW2-HQ | `show interfaces trunk` | Las 8 troncales con native vlan `999` |
| | DSW1-HQ y DSW2-HQ | `show cdp neighbors` | Ningun vecino llamado `Switch` |
| | DSW1-HQ y DSW2-HQ | `show ip interface brief` | `Vlan10` a `Vlan99` en `up/up` (DSW2 tambien) |
| | DSW1-HQ y DSW2-HQ | `show standby brief` | Active/Standby, nunca `Init` |
| | R-HQ | `show ip ospf neighbor` | Vecinos de ambos DSW en `FULL` |
| | R-HQ | `ping 136.0.0.1` y `ping 8.8.8.8` | 5/5 |
| Fase 2 | R-HQ | `show crypto isakmp sa` | 4 lineas `QM_IDLE` |
| | R-HQ | `show ip ospf neighbor` | 4 vecinos: 2 DSW, R-STI y R-ROM |
| | R-HQ | `ping 172.12.31.129` y `ping 172.12.9.161` | 5/5 |
| Servidores | cada uno | seccion `--- PRUEBA ---` del bloque C | resultado esperado del TXT |
| Fase 3 | DSW1-HQ | `show access-lists` | contadores incrementandose |

## 5. Problemas encontrados durante las pruebas y como quedaron resueltos en esta version

| Problema | Causa | Solucion incluida |
|---|---|---|
| ASW-A4 y SW-DC2 aparecian como `Switch` | No se cargo su configuracion | Cada equipo tiene su archivo y el punto de control `show cdp neighbors` lo detecta |
| `NATIVE_VLAN_MISMATCH` en DSW1-HQ | Troncales con nativa 1 | Los DSW traen nativa 999 en cada troncal |
| DSW2-HQ sin interfaces VLAN | Se perdio la parte de SVI | Fase 1 de DSW trae VLAN, SVI, HSRP y OSPF en bloques de 28 lineas |
| `Po1(SD)` / HSRP en `Init` | Capa 2 incompleta | Punto de control del EtherChannel antes de seguir |
| Servidores sin Internet para `apt` | Ruta por defecto por eth1 | Bloque A usa eth0 (10.177.0.1); el bloque B vuelve a eth1 |

## 6. Credenciales de laboratorio

| Uso | Usuario | Clave |
|---|---|---|
| Enable (todos) | - | `ZentrixEn2026` |
| Respaldo local | `adminlocal` | `ZentrixLocal2026` |
| RADIUS / correo / NFS | `justin`, `cesar`, `albert`, `angel`, `isaac`, `ereyes`, `victor` | `Zentrix2026` |
| Secreto RADIUS | - | `ZentrixRad2026` |
| Clave IPsec | - | `ZentrixVPN2026` |
| Clave OSPF | - | `Zentrix2026` |
| Comunidad SNMP (RO) | - | `ZentrixSNMP26` |

## 7. Limitaciones conocidas (documentarlas en el informe)

- Los comandos de QoS, DAI y `archive` pueden no existir en alguna imagen IOL: si un equipo da `Invalid input`, anotar el equipo y el comando, y justificar la limitacion como permite el PDF.
- Los switches IOL no soportan marcado QoS en capa 2: el marcado DSCP EF y LLQ estan en los routers.
- NFS dentro de un contenedor Docker puede no arrancar; RADIUS funciona igual.
- Los nodos Docker pueden perder lo instalado al detenerse: volver a pegar sus bloques.
- Despues de la Fase 3, las PC de prueba deben usar DHCP (DAI bloquea IP fija).
- La imagen MATE de PC-HQ-TI dio `No bootable device`: revisar con `ls -lh` y `qemu-img info` sobre la carpeta de la imagen y con `df -h`, y ejecutar `/opt/unetlab/wrappers/unl_wrapper -a fixpermissions`.
