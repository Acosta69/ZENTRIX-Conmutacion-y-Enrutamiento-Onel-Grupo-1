[⬅️ Volver a la portada principal](../README.md)

# 🚀 Tecnologías WAN, Política QoS y Virtualización de Data Center

Este documento fundamenta las decisiones de transporte WAN, priorización de tráfico crítico mediante **Calidad de Servicio (QoS)**, consolidación de servidores en **HQ** y el análisis crítico de riesgos en entornos de producción reales.

---

## 🌐 1. Comparativa de Tecnologías WAN y Justificación

Para interconectar la sede central de **Santo Domingo (HQ)** con **Santiago** y **La Romana**, se evaluaron tres alternativas de transporte empresarial:

| Tecnología WAN | Soporte Multicast (OSPF) | Cifrado Nativo | Costo y Viabilidad en PNETLab | Decisión |
| :--- | :---: | :---: | :--- | :---: |
| **GRE puro** | Sí | No | Bajo / Rápido, pero transmite tráfico en texto plano | Descartado |
| **VPN IPsec sitio a sitio** | No (requiere configuración adicional) | Sí | Cifra el tráfico, pero bloquea el multicast de OSPF por defecto | Descartado |
| **GRE sobre IPsec** | **Sí** | **Sí** | **Óptimo:** encapsula OSPF en GRE y cifra todo el túnel con IPsec | **Seleccionado** |

> **Conclusión de diseño:** **GRE sobre IPsec** permite que los routers `R-HQ`, `R-STI` y `R-ROM` intercambien adyacencias dinámicas **OSPF** a través de Internet simulado (`ISP`) manteniendo la confidencialidad e integridad de los datos mediante cifrado IPsec con claves precompartidas.

---

## 📞 2. Política de Calidad de Servicio (QoS) para Telefonía IP

Dado que **Zentrix** opera una mesa de ayuda de alto volumen en **Santo Domingo** (900 agentes en Call Center / Voz) y **Santiago** (500 agentes), las llamadas VoIP (`VLAN 15`) son sensibles al retardo (*latency*), variación de retardo (*jitter*) y pérdida de paquetes.

* **Clasificación y Marcado (DSCP):**
  * **Voz (`VLAN 15`):** Marcado con **DSCP EF (Expedited Forwarding – 46)** en el borde de acceso para garantizar cola de prioridad estricta (*Low Latency Queueing – LLQ*).
  * **Señalización VoIP:** Marcado con **DSCP AF31 / CS3** para evitar cortes en el establecimiento de llamadas.
  * **Tráfico Crítico de Gestión y Servicios (`VLAN 60` / `VLAN 99`):** Marcado con **DSCP AF21** con ancho de banda garantizado.
  * **Tráfico General de Datos (`Best Effort`):** Resto del tráfico de usuarios con manejo estándar.
* **Aplicación en Enlaces WAN:** Las políticas de salida (*service-policy output*) se aplican en las interfaces hacia los enlaces WAN / túneles para evitar que descargas masivas o copias de seguridad degraden la calidad de las llamadas entre sedes.

---

## 🖥️ 3. Virtualización del Centro de Datos (VLAN 60)

Los **6 servidores** de la granja de Santo Domingo (`SRV-AD-DNS`, `SRV-DHCP`, `SRV-WEB`, `SRV-MAIL`, `SRV-AAA-NFS` y `SRV-MON`) se despliegan sobre una arquitectura virtualizada bajo hipervisor (KVM/QEMU en PNETLab y equivalente a VMware ESXi / Proxmox VE en producción):

* **Ventajas operativas:**
  * Consolidación de hardware físico en HQ, reduciendo consumo energético y espacio en rack.
  * Aislamiento lógico por máquina virtual y snapshots rápidos antes de aplicar actualizaciones.
  * Integración directa con el direccionamiento estático de la **VLAN 60** (`10.10.25.160/27`).

---

## 🔍 4. Análisis Crítico y Riesgos Operativos

| Aspecto Evaluado | Limitación en Simulación | Mitigación en Producción Real |
| :--- | :--- | :--- |
| **Cifrado y Rendimiento CPU** | En PNETLab el cifrado IPsec se procesa por software sin impacto real de carga. | En producción se requieren routers con aceleración criptográfica por hardware (ASIC/VPN) para soportar el tráfico simultáneo de 1,400+ agentes. |
| **Redundancia de Internet (ISP)** | Se simula un único ISP con enlaces `/30` simples por sede. | Contratar doble proveedor (Dual-ISP) con BGP o SLA de failover automático en HQ. |
| **Punto Único en Router de Borde** | Existe un solo router de borde (`R-HQ`, `R-STI`, `R-ROM`) por ubicación. | Implementar parejas de routers en alta disponibilidad con HSRP/VRRP en el borde WAN. |
