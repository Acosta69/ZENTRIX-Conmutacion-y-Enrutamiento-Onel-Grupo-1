[⬅️ Volver a la portada principal](../README.md)

# 👥 Perfiles Técnicos, Defensa Individual y Plan Scrum

Este documento detalla las responsabilidades técnicas de cada integrante de **Zentrix (Empresa 1)**, los dominios asignados para la defensa oral y la planificación bajo el marco de trabajo **Scrum**.

---

## 🎯 1. Perfiles Técnicos y Defensa Individual

Cada integrante debe aportar configuraciones guardadas, pruebas con capturas reales y justificación de sus decisiones; además, debe explicar su dominio propio y al menos uno ajeno durante la defensa.

* **Justin Junior Rosario — Scrum Master e Ingeniero de Integración / Líder**
  * **Perfil funcional:** Integración, pruebas, tablero, informe, cotización y coordinación de entregables.
  * **Dominio de defensa complementario:** Seguridad y ACL.
* **César — Arquitecto de Red / Coordinador Adjunto**
  * **Perfil funcional:** VLSM, VLAN, troncales, LACP, STP, HSRP y diagramas.
  * **Dominio de defensa complementario:** OSPF / WAN.
* **Albert — Ingeniero de Enrutamiento y WAN / Coordinador Adjunto**
  * **Perfil funcional:** OSPF, NAT/PAT, ISP simulado, GRE sobre IPsec y conectividad.
  * **Dominio de defensa complementario:** Capa 2.
* **Ángel — Ingeniero de Seguridad**
  * **Perfil funcional:** SSHv2, AAA, RADIUS, *hardening*, ACL y seguridad de capa 2.
  * **Dominio de defensa complementario:** Servicios.
* **Isaac — Ingeniero de Servicios y Operaciones**
  * **Perfil funcional:** DNS, DHCP, web, correo, NFS/RADIUS y coordinación de operación.
  * **Dominio de defensa complementario:** Seguridad.
* **Emmanuel — Ingeniero de Apoyo en Conmutación**
  * **Perfil funcional:** Apoyo a César: switches de acceso, STP, troncales y pruebas HSRP.
  * **Dominio de defensa complementario:** WAN.
* **Víctor — Ingeniero de Apoyo en Automatización y Monitoreo**
  * **Perfil funcional:** Apoyo a Isaac: QoS, NTP, Syslog, SNMP, TFTP, virtualización y script.
  * **Dominio de defensa complementario:** Capa 2.

---

## 📋 2. Product Backlog y Planificación Scrum

Las prioridades y puntos conservan el backlog establecido por el Product Owner (Prof. Onel Luis Pelegrino), adaptando los responsables a los siete integrantes del equipo.

| HU | Sprint | Historia de Usuario / Alcance | Prioridad | Puntos | Responsable |
| :---: | :---: | :--- | :---: | :---: | :--- |
| **01** | 0 | Identidad corporativa y perfiles del equipo | Alta | 3 | Justin |
| **02–04** | 1 | Direccionamiento VLSM, VLANs y redundancia Capa 2 | Alta | 5+5+5 | César / Emmanuel |
| **05** | 2 | Redundancia de primer salto (HSRP) | Alta | 5 | César / Emmanuel |
| **06–07** | 2 | Enrutamiento OSPF, PAT y publicación web | Alta | 8+5 | Albert |
| **08** | 3 | Túneles WAN GRE sobre IPsec | Alta | 8 | Albert |
| **09** | 3 | Servicios centralizados (DNS, DHCP, Web, Correo) | Alta | 8 | Isaac |
| **10** | 3 | Administración segura SSH, AAA y usuarios NFS/RADIUS | Alta | 5 | Ángel / Isaac |
| **11–12** | 4 | Seguridad de Capa 2 y listas de control de acceso (ACL) | Alta / Media | 8+5 | Ángel |
| **13–16** | 4 | QoS de voz, operación/monitoreo, script y virtualización | Media / Baja | 3+5+3+2 | Isaac / Víctor |
| **17** | 4 | Informe técnico final (APA 7) y cotización | Alta | 8 | Justin / Equipo |
| **18** | 4 | Sucursales Puerto Plata y Barahona *(opcional)* | Baja | 5 | No comprometido |

---

## 📦 3. Matriz de Entregables y Estado Documental

| # | Entregable | Responsable | Situación Documental |
| :---: | :--- | :--- | :--- |
| **1** | Identidad y perfiles | Justin | Redactado; validar roles y nombres legales completos. |
| **2** | Informe APA 7 | Justin / Todos | Base técnica documentada; incorporar evidencias y diagramas L2/L3 separados. |
| **3** | Topología PNETLab | César / Albert | Exportación funcional pendiente de adjuntar en `/lab`. |
| **4** | Running-config | Todos | Archivos reales pendientes de adjuntar en `/configs`. |
| **5** | Cotización | Justin / César | Estimación incluida; validar precios de referencia. |
| **6** | Evidencia Scrum | Justin / Todos | Tablero, actas, *burndown* y coevaluación pendientes. |
| **7** | Automatización | Víctor / Isaac | Código y salida real pendientes. |
| **8** | Defensa oral | Todos | Ensayar y validar funcionamiento integral. |
