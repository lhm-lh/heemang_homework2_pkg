import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class HeemangServer(Node):
    def __init__(self):
        super().__init__('heemang_server')

        # 과제 기본 서비스: AddTwoInts
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.handle_add_two_ints)
        self.get_logger().info("Heemang Server Ready!")

    def handle_add_two_ints(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f"Request: {request.a} + {request.b} = {response.sum}")
        return response


def main(args=None):
    rclpy.init(args=args)
    node = HeemangServer()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
