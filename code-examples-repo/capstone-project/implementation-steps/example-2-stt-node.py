# In capstone_robot/capstone_robot/stt_node.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class STTNode(Node):
    def __init__(self):
        super().__init__('stt_node')
        self.publisher_ = self.create_publisher(String, 'voice_command_text', 10)
        self.get_logger().info('STT Node ready. Waiting for voice input...')
        # Simulate voice input for demonstration
        self.timer = self.create_timer(5.0, self.simulate_voice_input)

    def simulate_voice_input(self):
        # In a real scenario, this would come from a microphone
        command = "pick up the water bottle from the table and put it in the fridge"
        msg = String()
        msg.data = command
        self.publisher_.publish(msg)
        self.get_logger().info(f'Simulated voice command: "{command}"')
        self.timer.cancel() # Only simulate once for this example

def main(args=None):
    rclpy.init(args=args)
    node = STTNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()