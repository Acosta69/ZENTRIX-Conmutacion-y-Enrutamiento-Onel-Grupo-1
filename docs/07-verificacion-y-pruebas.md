[⬅️ Volver a la portada principal](../README.md)

# 🧪 Verificación de Red, Defensa Técnica y Referencias (APA 7)

Este documento reúne los comandos de validación operativa para comprobar el funcionamiento de **Zentrix** en **PNETLab**, la estructura recomendada para la defensa oral y las referencias normativas y técnicas bajo **APA 7**.

---

## 🛠️ 1. Matriz de Comandos de Verificación por Dominio

| Dominio Técnico | Comandos de Verificación / Pruebas | Resultado Esperado |
| :--- | :--- | :--- |
| **Conmutación, LACP y STP** | `show etherchannel summary`, `show spanning-tree vlan 10`, `show interfaces trunk` | *Port-channel* activo (`SU`), raíz de árbol definida y **VLAN 999** como nativa sin errores de inconsistencia. |
| **Redundancia de Primer Salto (HSRP)** | `show standby brief` | Estado `Active` y `Standby` negociado correctamente sobre las direcciones IP virtuales (`.1`, `.65`, `.161`) en HQ y Santiago. |
| **Enrutamiento OSPF** | `show ip ospf neighbor`, `show ip route ospf` | Vecindades en estado `FULL` entre `R-HQ`, `R-STI`, `R-ROM` y switches Capa 3; rutas inter-área (`IA`) aprendidas en todas las sedes. |
| **Túneles WAN y NAT** | `show interface tunnel1`, `show crypto ipsec sa`, `show ip nat translations` | Túneles GRE levantados (`up/up`), contadores IPsec encriptando/desencriptando paquetes y traducciones PAT / NAT estático activas. |
| **Seguridad, AAA y ACLs** | `show access-lists`, `show port-security interface ...`, `show ip dhcp snooping` | Coincidencias (*matches*) en las reglas de filtrado hacia `VLAN 60` y `VLAN 99`, puertos seguros activos y protección DHCP/DAI operativa. |
| **Servicios y Monitoreo** | Pruebas de resolución DNS (`zentrix.com.do`), asignación DHCP, acceso web/correo, `show ntp status`, `show snmp` | Resolución de nombres funcional, leases entregados desde `SRV-DHCP`, sincronización horaria y registros de monitoreo activos. |

---

## 🎤 2. Lineamientos para la Defensa Técnica

* **Evidencia real:** Cada integrante debe respaldar sus configuraciones con capturas reales en PNETLab, archivos `running-config` guardados y pruebas de conectividad/fallo (*failover*).
* **Dominio principal y complementario:** Cada miembro defenderá su rol principal y al menos un dominio adicional del proyecto para demostrar visión integral de la red.
* **Coherencia documental:** Todo lo mostrado en la topología y en la defensa debe coincidir con las tablas VLSM, puertos, direcciones IP y políticas documentadas en este repositorio.

---

## 📚 3. Referencias (Estilo APA 7)

* Cisco Systems. (s. f.). *Cisco IOS configuration guides and command references* (Routing, Switching, IP Services, Security, and QoS). Cisco.
* Instituto Tecnológico de las Américas (ITLA). (2026). *Guía de proyecto final: Empresa 1 — Soporte Técnico IT y Gestión de Infraestructura (ENSA – TI-203)*. Centro de Excelencia de Redes y Seguridad.
* IETF. (2000). *Generic Routing Encapsulation (GRE)* (RFC 2784). Internet Engineering Task Force.
* Kent, C., & Seo, K. (2005). *Security architecture for the Internet Protocol* (RFC 4301). Internet Engineering Task Force.
* Moy, J. (1998). *OSPF Version 2* (RFC 2328). Internet Engineering Task Force.
