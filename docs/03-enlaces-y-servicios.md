[⬅️ Volver a la portada principal](../README.md)

# 🔗 Enlaces WAN/LAN, Enrutamiento OSPF y Servicios Centralizados

Este documento detalla la conectividad de transporte (enlaces públicos, túneles cifrados GRE/IPsec y enlaces internos Capa 3), la distribución de áreas OSPF y la arquitectura de servidores alojados en el centro de datos de Santo Domingo (HQ).

---

## 🛰️ 1. Tabla de Enlaces WAN, Túneles e Interconexiones L3

| Enlace / Túnel | Extremo A | Extremo B | Subred / CIDR | Área OSPF |
| :--- | :--- | :--- | :---: | :---: |
| **WAN Pública HQ** | `R-HQ` | `ISP` | `200.10.1.0/30` | No en OSPF (NAT / Default) |
| **WAN Pública Santiago** | `R-STI` | `ISP` | `200.10.2.0/30` | No en OSPF (NAT / Default) |
| **WAN Pública La Romana** | `R-ROM` | `ISP` | `200.10.3.0/30` | No en OSPF (NAT / Default) |
| **Túnel 1 (HQ ↔ Santiago)** | `R-HQ` (`Tunnel1`) | `R-STI` (`Tunnel1`) | `172.16.1.0/30` | Área 0 (*Backbone*) |
| **Túnel 2 (HQ ↔ La Romana)** | `R-HQ` (`Tunnel2`) | `R-ROM` (`Tunnel2`) | `172.16.2.0/30` | Área 0 (*Backbone*) |
| **Enlace L3 HQ 1** | `R-HQ` | `DSW1-HQ` | `10.10.255.0/30` | Área 0 |
| **Enlace L3 HQ 2** | `R-HQ` | `DSW2-HQ` | `10.10.255.4/30` | Área 0 |
| **Enlace L3 Santiago 1** | `R-STI` | `DSW1-STI` | `10.20.255.0/30` | Área 1 |
| **Enlace L3 Santiago 2** | `R-STI` | `DSW2-STI` | `10.20.255.4/30` | Área 1 |

---

## ⚙️ 2. Resumen de Decisiones Técnicas de Diseño

| Dominio | Decisión Técnica Adoptada | Justificación Operativa |
| :--- | :--- | :--- |
| **OSPF Multiárea** | **Área 0** (HQ y túneles), **Área 1** (Santiago), **Área 2** (La Romana) | Aísla las actualizaciones LSA por sucursal y reduce la carga de CPU/memoria en los routers. |
| **Redundancia L2 / L3** | **LACP** entre switches y **HSRP** en HQ y Santiago | Elimina puntos únicos de fallo y duplica el ancho de banda troncal mediante *EtherChannel*. |
| **Túneles WAN** | **GRE sobre IPsec** con claves precompartidas | Permite transportar tráfico multicast de OSPF sobre enlaces públicos cifrados. |
| **Traducción NAT** | **PAT** para navegación saliente + **NAT Estático** para web | Permite salida a Internet de todas las sedes y publica `www.zentrix.com.do` desde HQ. |
| **Gobierno y Gestión** | **VLAN 99**, **SSHv2**, **AAA/RADIUS**, **Syslog**, **SNMPv3** y **NTP** | Centraliza el control administrativo, auditoría de eventos y sincronización horaria exacta. |

---

## 🖥️ 3. Servicios Centralizados del Centro de Datos (VLAN 60 – HQ)

Todos los servicios críticos residen en la **VLAN 60** (`10.10.25.160/27`, Gateway HSRP `10.10.25.161`) en Santo Domingo y son accesibles desde las sucursales a través de los túneles seguros:

| Servidor | Dirección IP | Servicios / Funciones Alojadas |
| :--- | :---: | :--- |
| **SRV-AD-DNS** | `10.10.25.164` | Resolución DNS interna (`zentrix.com.do`), directa e inversa (*PTR*). |
| **SRV-DHCP** | `10.10.25.165` | Asignación dinámica multi-VLAN centralizada mediante `ip helper-address` en todas las sedes. |
| **SRV-WEB** | `10.10.25.166` | Portal web corporativo `www.zentrix.com.do` (HTTP/HTTPS y publicación mediante NAT estático). |
| **SRV-MAIL** | `10.10.25.167` | Servicio de correo interno (`@zentrix.com.do`) mediante protocolos SMTP e IMAP. |
| **SRV-AAA-NFS** | `10.10.25.168` | Autenticación RADIUS para acceso administrativo a equipos de red y almacenamiento compartido NFS. |
| **SRV-MON** | `10.10.25.169` | Operaciones centralizadas: **NTP** (reloj maestro), **Syslog** (bitácoras), **SNMP** (monitoreo) y **TFTP** (respaldos de configuración). |
