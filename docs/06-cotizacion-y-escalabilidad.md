[⬅️ Volver a la portada principal](../README.md)

# 💰 Cotización Referencial y Escalabilidad a 5 Años

Este documento presenta la estimación económica académica de referencia en **pesos dominicanos (RD$)** para desplegar la infraestructura multisede de **Zentrix**, el cálculo del ITBIS (18 %) y la proyección de crecimiento a 5 años.

> **Nota académica:** Los precios de hardware, servidores, licenciamiento y servicios son estimaciones de referencia académica para fines de evaluación en el proyecto ENSA (TI-203); antes de su entrega final o uso comercial deben validarse con cotizaciones vigentes de proveedores.

---

## 🧾 1. Cotización de Hardware e Infraestructura (Referencia RD$)

| Ítem / Componente | Cantidad | Precio Unitario (RD$) | Subtotal (RD$) |
| :--- | :---: | :---: | :---: |
| **Routers Empresariales (Borde / WAN)** (`R-HQ`, `R-STI`, `R-ROM`) | 3 | 145,000.00 | 435,000.00 |
| **Switches Capa 3 (Distribución / Núcleo)** (`DSW1-HQ`, `DSW2-HQ`, `DSW1-STI`, `DSW2-STI`) | 4 | 120,000.00 | 480,000.00 |
| **Switches Capa 2 (Acceso PoE / Troncal)** (8 HQ + 4 STI + 2 ROM) | 14 | 38,000.00 | 532,000.00 |
| **Servidores / Hosts de Virtualización (Data Center HQ)** (`VLAN 60`) | 6 | 195,000.00 | 1,170,000.00 |
| **Teléfonos IP / Terminales de Operación** (`VLAN 15`) | 100 | 6,500.00 | 650,000.00 |
| **Estaciones de Trabajo / Puestos de Operación** | 100 | 32,000.00 | 3,200,000.00 |
| **Cableado Estructurado, Racks, UPS y Canalización** | 1 | 480,000.00 | 480,000.00 |
| **Implementación, Configuración y Puesta en Marcha** | 1 | 350,000.00 | 350,000.00 |

---

## 📊 2. Resumen Económico con ITBIS (18 %)

| Concepto | Monto (RD$) |
| :--- | :---: |
| **Subtotal antes de ITBIS** | `6,997,000.00` |
| **ITBIS (18 %)** | `1,259,460.00` |
| **Total General Estimado (RD$)** | **`8,256,460.00`** |

*(Nota: Verifica que el subtotal y el cálculo del 18 % de ITBIS en tu informe final coincidan exactamente con las partidas de hardware, licencias y mano de obra que defina el equipo).*

---

## 📈 3. Escalabilidad y Proyección a 5 Años

El diseño de **Zentrix** está preparado para absorber el crecimiento orgánico de usuarios y servicios sin rediseñar el núcleo de red:

* **Direccionamiento VLSM con +40 % de holgura:** Cada subred departamental en **Santo Domingo (`10.10.0.0/16`)**, **Santiago (`10.20.0.0/16`)** y **La Romana (`10.30.0.0/16`)** cuenta con capacidad proyectada para expansión de personal y estaciones de trabajo.
* **Arquitectura OSPF Multiárea y Núcleo Escalable:** Permite sumar nuevas áreas o sucursales sin saturar las tablas de enrutamiento ni degradar la convergencia.
* **Redundancia L2 / L3 (LACP y HSRP):** Facilita añadir switches de acceso adicionales y mantener la continuidad operativa ante fallas de enlace o gateway.
* **Crecimiento de Servicios (VLAN 60):** La virtualización de los 6 servidores permite ampliar recursos (CPU, RAM, almacenamiento) y desplegar nuevos servicios corporativos conforme crezca la demanda de clientes y agentes.
