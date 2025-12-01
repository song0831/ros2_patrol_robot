import rclpy
from rclpy.node import Node
from tf2_ros import TransformListener, Buffer # 监听器和缓存
from geometry_msgs.msg import TransformStamped  # 消息接口
from tf_transformations import euler_from_quaternion
import math

class TFListener(Node):
    def __init__(self):
        super().__init__('tf_listener')
        self.buffer = Buffer()
        self.listener = TransformListener(self.buffer, self)
        self.timer = self.create_timer(1, self.get_transform)

    def get_transform(self):
        """
        实时查询坐标关系 Buffer
        """
        try:
            result = self.buffer.lookup_transform('map', 'base_footprint',
                        rclpy.time.Time(seconds=0.0), rclpy.time.Duration(seconds=1.0))
            transform = result.transform
            self.get_logger().info(f'平移：{transform.translation}')
            self.get_logger().info(f'旋转：{transform.rotation}')
            rotation_euler = euler_from_quaternion(
                [transform.rotation.x,
                transform.rotation.y,
                transform.rotation.z,
                transform.rotation.w]
            )
            self.get_logger().info(f'欧拉角：{rotation_euler}')

        except Exception as e:
            self.get_logger().warn(f'坐标变换获取失败：原因{str(e)}')
        

def main():
    rclpy.init()
    node = TFListener()
    rclpy.spin(node)
    rclpy.shutdown()