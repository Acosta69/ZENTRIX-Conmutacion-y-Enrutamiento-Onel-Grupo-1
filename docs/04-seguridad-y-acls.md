[⬅️ Volver a la portada principal](../README.md)

# 🛡️ Seguridad de Red, Endurecimiento y Políticas ACL

Este documento reúne los controles preventivos de Capa 2 y Capa 3, los mecanismos de autenticación y cifrado, y las reglas de filtrado de tráfico mediante **Listas de Control de Acceso (ACLs)** para proteger la infraestructura de **Zentrix**.

---

## 🔒 1. Matriz de Amenazas y Controles Aplicados

| Amenaza / Riesgo Identificado | Controles Aplicados en la Arquitectura |
| :--- | :--- |
| **Acceso no autorizado por consola o red de gestión** | **SSHv2**, **AAA con RADIUS** (`SRV-AAA-NFS`), segmentación en **VLAN 99** y bloqueo del acceso no autorizado hacia la red de gestión. |
| **Suplantación de puertos o ataques en Capa 2** | **DHCP Snooping**, **Dynamic ARP Inspection (DAI)**, **Port Security**, **VLAN nativa 999** y puertos sin uso estacionados en **VLAN 666**. |
| **Intercepción o alteración del tráfico entre sedes** | Cifrado **IPsec** encapsulando túneles **GRE** para el tráfico inter-sede (`R-HQ`, `R-STI`, `R-ROM`). |
| **Tráfico lateral indebido hacia servidores o gestión** | **ACLs** aplicadas en los puntos de control de red para restringir el acceso a la **VLAN 60** y la **VLAN 99**. |

---

## 🚧 2. Políticas de Listas de Control de Acceso (ACLs)

Las reglas de filtrado se diseñan bajo el principio de **mínimo privilegio** para aislar los servidores críticos de Santo Domingo (`VLAN 60`) y la red de administración (`VLAN 99`):

* **Acceso a `SRV-AD-DNS` (`10.10.25.164`) y `SRV-DHCP` (`10.10.25.165`):** Permitido desde las subredes de usuarios y sucursales para consultas DNS y peticiones DHCP (vía *relay* `ip helper-address`).
* **Acceso a `SRV-WEB` (`10.10.25.166`) y `SRV-MAIL` (`10.10.25.167`):** Permitido en los puertos de servicio correspondientes (HTTP/HTTPS y SMTP/IMAP), restringiendo tráfico no autorizado hacia puertos administrativos o de gestión.
* **Acceso a `SRV-AAA-NFS` (`10.10.25.168`) y `SRV-MON` (`10.10.25.169`):** Restringido a los hosts de administración, equipos de red y estaciones de TI autorizadas (autenticación RADIUS, NTP, Syslog, SNMP y TFTP).
* **Bloqueo hacia la VLAN de Gestión (`VLAN 99`):** Se deniega el acceso directo a las IPs de gestión de switches y routers desde VLANs de usuarios comunes (como Call Center o Ventas), permitiendo la administración únicamente desde estaciones autorizadas de TI / red de gestión.
