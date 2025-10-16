# Imagen base oficial de ROS 2 Jazzy Desktop
FROM osrf/ros:jazzy-desktop

# Usar bash como shell
SHELL ["/bin/bash", "-lc"]

# Instalar herramientas mínimas
RUN apt update && apt install -y \
    python3-colcon-common-extensions \
    python3-matplotlib \
    nano && \
    rm -rf /var/lib/apt/lists/*

# Crear workspace vacío dentro de la imagen
RUN mkdir -p /root/ros2_ws/src /ros2_ws/data

# Establecer directorio de trabajo
WORKDIR /root/ros2_ws

# Usar el entrypoint oficial para ROS
ENTRYPOINT ["/ros_entrypoint.sh"]
CMD ["bash"]
