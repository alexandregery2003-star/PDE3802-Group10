import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


class CircleTF(Node):

    def __init__(self):
        super().__init__('circle_tf_node')
        self.br = TransformBroadcaster(self)
        self.t0 = self.get_clock().now()
        self.create_timer(0.05, self.tick)

    def make_transform(self, name, angle, stamp):
        t = TransformStamped()

        t.header.stamp = stamp
        t.header.frame_id = 'camera_optical_frame'
        t.child_frame_id = name

        t.transform.translation.x = 0.2 * math.cos(angle)
        t.transform.translation.y = 0.0
        t.transform.translation.z = 0.5 + 0.2 * math.sin(angle)

        t.transform.rotation.y = math.sin(angle / 2)
        t.transform.rotation.w = math.cos(angle / 2)

        return t

    def tick(self):
        now = self.get_clock().now()
        a = 0.5 * (now - self.t0).nanoseconds * 1e-9

        t1 = self.make_transform(
            'fake_object', a, now.to_msg()
        )

        t2 = self.make_transform(
            'fake_object_2', a + math.pi, now.to_msg()
        )

        self.br.sendTransform([t1, t2])


def main():
    rclpy.init()
    node = CircleTF()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.try_shutdown()
