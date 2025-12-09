import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class HeemangClient(Node):
    def __init__(self):
        super().__init__('heemang_client')

        self.client = self.create_client(AddTwoInts, 'add_two_ints')

        while not self.client.wait_for_service(1.0):
            self.get_logger().info("Waiting for server...")

        req = AddTwoInts.Request()
        req.a = 7
        req.b = 8

        future = self.client.call_async(req)
        rclpy.spin_until_future_complete(self, future)

        self.get_logger().info(f"Result: {future.result().sum}")


def main(args=None):
    rclpy.init(args=args)
    node = HeemangClient()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
