[⬅️ Volver a la portada principal](../README.md)

# 🌐 Alcance, Topología Jerárquica y Direccionamiento VLSM

La arquitectura de red de **Zentrix** conecta tres sedes obligatorias mediante un diseño jerárquico escalable:
* **Santo Domingo (HQ):** Sede central y núcleo de servicios (Centro de Datos). Modelo jerárquico de núcleo colapsado con distribución redundante (`DSW1-HQ` / `DSW2-HQ`).
* **Santiago (STI):** Sucursal regional con capa de distribución redundante (`DSW1-STI` / `DSW2-STI`).
* **La Romana (ROM):** Sucursal con topología *router-on-a-stick* (`R-ROM`) y conmutación de acceso redundante (`SW1-ROM` / `SW2-ROM`).

---

## 🏢 1. Segmentación Departamental en VLANs

| Área Organizacional | Correspondencia Operativa en Red |
| :--- | :--- |
| **Mesa de Ayuda (Help Desk)** | Call Center (VLAN 10) y Telefonía IP / Voz (VLAN 15) |
| **Dirección General y Administración** | Ventas (VLAN 20), Administración (VLAN 30), Gerencia (VLAN 40) y RR. HH. (VLAN 45) |
| **Operaciones de Redes y Sistemas** | Departamento de TI (VLAN 50 / 40 / 30) y Gestión de Equipos (VLAN 99) |
| **Infraestructura y Servicios Digitales** | Granja de Servidores en HQ (VLAN 60) |
| **Laboratorio Técnico y Pruebas** | Área de TI y Logística (VLAN 70 en HQ) |

> **VLANs Especiales de Seguridad:** Se establece la **VLAN 999** como VLAN nativa en todos los enlaces troncales y la **VLAN 666** como VLAN de estacionamiento (*blackhole*) para puertos sin uso, ambas sin direccionamiento IP asignado.

---

## 🧮 2. Plan de Direccionamiento VLSM por Sede

Se asigna un bloque privado clase A `/16` por sede (`10.10.0.0/16` HQ, `10.20.0.0/16` Santiago, `10.30.0.0/16` La Romana). Para calcular la capacidad futura se aplica la fórmula $\lceil \text{empleados} \times 1.40 \rceil$ (+40 % de crecimiento proyectado).

### 📍 Sede Central: Santo Domingo (`10.10.0.0/16`)

| VLAN | Departamento | Usuarios Hoy | Proyección (+40%) | Subred / CIDR | Gateway (HSRP / SVI) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **10** | Call Center | 900 | 1,260 | `10.10.0.0/21` | `10.10.0.1` |
| **15** | Voz (Terminales IP) | 900 | 1,260 | `10.10.8.0/21` | `10.10.8.1` |
| **20** | Ventas | 500 | 700 | `10.10.16.0/22` | `10.10.16.1` |
| **30** | Administración | 300 | 420 | `10.10.20.0/23` | `10.10.20.1` |
| **40** | Gerencia | 120 | 168 | `10.10.22.0/24` | `10.10.22.1` |
| **45** | Recursos Humanos (RR. HH.) | 80 | 112 | `10.10.23.0/25` | `10.10.23.1` |
| **50** | Tecnología (TI) | 80 | 112 | `10.10.24.0/25` | `10.10.24.1` |
| **60** | Servidores (Data Center) | 6 | 9 | `10.10.25.160/27` | `10.10.25.161` |
| **70** | Logística / Laboratorio | 20 | 28 | `10.10.25.192/26` | `10.10.25.193` |
| **99** | Gestión de Dispositivos | — | — | `10.10.25.64/26` | `10.10.25.65` |

### 📍 Sucursal Santiago (`10.20.0.0/16`)

| VLAN | Departamento | Usuarios Hoy | Proyección (+40%) | Subred / CIDR | Gateway (HSRP / SVI) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **10** | Call Center | 500 | 700 | `10.20.0.0/22` | `10.20.0.1` |
| **15** | Voz (Terminales IP) | 500 | 700 | `10.20.4.0/22` | `10.20.4.1` |
| **20** | Ventas | 400 | 560 | `10.20.8.0/22` | `10.20.8.1` |
| **30** | Administración | 200 | 280 | `10.20.12.0/23` | `10.20.12.1` |
| **40** | Tecnología (TI) | 100 | 140 | `10.20.14.0/24` | `10.20.14.1` |
| **99** | Gestión de Dispositivos | — | — | `10.20.15.0/27` | `10.20.15.1` |

### 📍 Sucursal La Romana (`10.30.0.0/16`)

| VLAN | Departamento | Usuarios Hoy | Proyección (+40%) | Subred / CIDR | Gateway (Subinterfaz) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **10** | Oficina General | 120 | 168 | `10.30.0.0/24` | `10.30.0.1` |
| **20** | Ventas | 60 | 84 | `10.30.1.0/25` | `10.30.1.1` |
| **30** | Tecnología (TI) | 20 | 28 | `10.30.1.128/27` | `10.30.1.129` |
| **99** | Gestión de Dispositivos | — | — | `10.30.1.160/28` | `10.30.1.161` |

> **Nota de redundancia HSRP:** En **HQ** y **Santiago**, la primera IP utilizable (`.1` / `.65` / `.161`) corresponde a la **IP Virtual de HSRP**, mientras que las siguientes dos direcciones utilizables corresponden a las interfaces virtuales (SVI) físicas de `DSW1` y `DSW2`.
