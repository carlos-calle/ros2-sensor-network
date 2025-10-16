# ROS 2 Sensor Network con Docker (Jazzy)

Proyecto de ejemplo para **ROS 2 (Jazzy, Ubuntu 24.04)** que emula una red de sensores con **nodos en Python**. Incluye:
- `sensor_node`: publicador de temperaturas aleatorias cada 1 s.
- `reader_node` y `reader_node2`: suscriptores al tópico `sensor_data`.
- `plotter_node`: suscriptor que grafica cada 5 s y guarda un PNG en un volumen compartido.

> **Objetivo:** preparar el contenedor, crear el workspace, compilar con `colcon`, ejecutar nodos en terminales separadas y resolver el reto con **Dockerfile + volúmenes (bind mounts)**.

---

## 🧱 Estructura del repositorio

```plaintext
.
├── src/
│   └── sensor_program/
│       ├── package.xml
│       ├── setup.py
│       ├── sensor_program/
│       │   ├── __init__.py
│       │   ├── sensor_node.py
│       │   ├── reader_node.py
│       │   ├── reader_node2.py
│       │   └── plotter_node.py
│       └── test/
├── data/                   # salida de imágenes (PNG) del plotter
├── Dockerfile
├── .gitignore
└── README.md
```

**Paquete ROS 2:** `sensor_program` (tipo `ament_python`).  
**Tópico:** `/sensor_data` (`std_msgs/String`).

---

## 🧰 Requisitos

- **Docker** (host).  
- No necesitas ROS 2 instalado en el host (se usa la imagen oficial: `osrf/ros:jazzy-desktop`).

---

## 🚀 Inicio rápido

### 1) Construir la imagen personalizada

Desde la raíz del repo (donde está el `Dockerfile`):

```docker build -t ros2_sensor_image .```

### 2) Crear el contenedor con volúmenes desde el principio

```docker run -it --name ros2_ws_reto   -v "$(pwd)/src:/root/ros2_ws/src"   -v "$(pwd)/data:/ros2_ws/data"   ros2_sensor_image bash```

### 3) Compilar el workspace dentro del contenedor
```
source /opt/ros/jazzy/setup.bash
cd /root/ros2_ws
colcon build
source install/setup.bash
```
### 4) Ejecutar nodos (en terminales separadas)

```ros2 run sensor_program sensor_node```

```docker exec -it ros2_ws_reto bash -lc "source /opt/ros/jazzy/setup.bash; source /root/ros2_ws/install/setup.bash; ros2 run sensor_program reader_node"```

```docker exec -it ros2_ws_reto bash -lc "source /opt/ros/jazzy/setup.bash; source /root/ros2_ws/install/setup.bash; ros2 run sensor_program reader_node2"```

```docker exec -it ros2_ws_reto bash -lc "source /opt/ros/jazzy/setup.bash; source /root/ros2_ws/install/setup.bash; ros2 run sensor_program plotter_node"```

---

## 🧩 Descripción de los nodos

- **sensor_node.py**  
  Publica cada 1 s un `String` con el formato "Temperatura: <valor> C" (valor entero aleatorio 20–30).

- **reader_node.py**  
  Se suscribe a `/sensor_data` y registra cada mensaje por consola.

- **reader_node2.py**  
  Segundo suscriptor a `/sensor_data` para comprobar recepción simultánea.

- **plotter_node.py**  
  Se suscribe, acumula valores y **cada 5 s** genera `/ros2_ws/data/sensor_plot.png` (montado como `./data/` en el host).  
  Usa `matplotlib` en modo `Agg` (sin GUI) y crea la carpeta si no existe.

---

## 🧪 Verificación y flujo de trabajo

1. **Compilar** tras cambios:
```
cd /root/ros2_ws
colcon build
source install/setup.bash
```
2. **Ejecutar** publicador y suscriptores en terminales separadas.

3. **Observar**:
   - `reader_node` y `reader_node2` deben imprimir mensajes simultáneamente.
   - `plotter_node` debe generar/actualizar `./data/sensor_plot.png` cada ~5 s.

---


## 🧹 Limpieza
```
docker stop ros2_ws_reto
docker rm ros2_ws_reto
docker rmi ros2_sensor_image
```
---

## 📄 Licencia

MIT .

---

## 🙌 Créditos

Desarrollado como práctica de **Introducción a ROS 2 con Docker**, utilizando `ament_python`, `std_msgs/String` y ejecución multi-terminal en contenedores.
