import os
import re
import time
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

class PlotterNode(Node):
    def __init__(self):
        super().__init__('plotter_node')
        self.subscription = self.create_subscription(
            String, 'sensor_data', self.listener_callback, 10)

        self.values = []
        self.timestamps = []
        self.last_plot_ts = time.time()
        self.plot_period = 5.0
        self.data_dir = '/ros2_ws/data'
        os.makedirs(self.data_dir, exist_ok=True)  # clave para evitar error
        self.timer = self.create_timer(1.0, self.plot_if_needed)

    def listener_callback(self, msg: String):
        m = re.search(r'(-?\d+(\.\d+)?)', msg.data)
        if m:
            val = float(m.group(1))
            self.values.append(val)
            self.timestamps.append(time.time())
        else:
            self.get_logger().warn(f'Formato no reconocido: "{msg.data}"')

    def plot_if_needed(self):
        now = time.time()
        if now - self.last_plot_ts < self.plot_period:
            return

        self.last_plot_ts = now
        if not self.values:
            self.get_logger().info('Sin datos aún para graficar...')
            return

        try:
            plt.figure()
            t0 = self.timestamps[0]
            x = [ts - t0 for ts in self.timestamps]
            plt.plot(x, self.values, marker='o')
            plt.xlabel('Tiempo (s)')
            plt.ylabel('Temperatura (°C)')
            plt.title('Temperatura recibida')
            out_path = f'{self.data_dir}/sensor_plot.png'
            plt.savefig(out_path, bbox_inches='tight')
            plt.close()
            self.get_logger().info(f'Gráfico guardado en: {out_path}')
        except Exception as e:
            self.get_logger().error(f'Error al graficar: {e}')

def main(args=None):
    rclpy.init(args=args)
    node = PlotterNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
