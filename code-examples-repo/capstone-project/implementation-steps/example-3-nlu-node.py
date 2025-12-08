# In capstone_robot/capstone_robot/nlu_node.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json

class NLUNode(Node):
    def __init__(self):
        super().__init__('nlu_node')
        self.subscription = self.create_subscription(
            String,
            'voice_command_text',
            self.command_callback,
            10)
        self.publisher_ = self.create_publisher(String, 'parsed_command', 10)
        self.get_logger().info('NLU Node ready.')

    def command_callback(self, msg):
        command_text = msg.data
        self.get_logger().info(f'Received command: "{command_text}"')

        # Simple rule-based parsing for demonstration
        intent = "pick_and_place"
        object_name = "water_bottle"
        source_location = "table"
        destination_location = "fridge"

        parsed_command = {
            "intent": intent,
            "object": object_name,
            "source": source_location,
            "destination": destination_location
        }
        
        parsed_msg = String()
        parsed_msg.data = json.dumps(parsed_command)
        self.publisher_.publish(parsed_msg)
        self.get_logger().info(f'Parsed command: {parsed_msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = NLUNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()