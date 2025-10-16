import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ReaderNode2(Node):
    def __init__(self):
        super().__init__('reader_node2')
        self.subscription = self.create_subscription(
            String, 'sensor_data', self.listener_callback, 10)

    def listener_callback(self, msg: String):
        self.get_logger().info(f'[reader2] Recibido: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = ReaderNode2()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
