# This would involve calling Nav2 actions
# For simulation, we assume Nav2 is running and receives goals
# In capstone_robot/capstone_robot/robot_controller_node.py (simplified)
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json

class RobotControllerNode(Node):
    def __init__(self):
        super().__init__('robot_controller_node')
        self.action_subscription = self.create_subscription(
            String,
            'robot_actions',
            self.action_callback,
            10)
        self.get_logger().info('Robot Controller Node ready.')

    def action_callback(self, msg):
        action = json.loads(msg.data)
        action_type = action["type"]
        self.get_logger().info(f"Executing robot action: {action_type}")

        if action_type == "navigate":
            target_pose = action["target_pose"]
            self.get_logger().info(f"Navigating to: {target_pose}")
            # Here you would send a goal to Nav2
        elif action_type == "pick":
            target_object_pose = action["target_object_pose"]
            self.get_logger().info(f"Picking object at: {target_object_pose}")
            # Here you would send commands to MoveIt for grasping
        elif action_type == "place":
            target_location = action["target_location"]
            self.get_logger().info(f"Placing object at: {target_location}")
            # Here you would send commands to MoveIt for placing

def main(args=None):
    rclpy.init(args=args)
    node = RobotControllerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()