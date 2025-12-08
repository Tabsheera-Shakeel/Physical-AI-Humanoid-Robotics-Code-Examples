# In capstone_robot/capstone_robot/task_planner_node.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json
import time

class TaskPlannerNode(Node):
    def __init__(self):
        super().__init__('task_planner_node')
        self.command_subscription = self.create_subscription(
            String,
            'parsed_command',
            self.command_callback,
            10)
        self.objects_subscription = self.create_subscription(
            String,
            'detected_objects',
            self.objects_callback,
            10)
        self.action_publisher = self.create_publisher(String, 'robot_actions', 10)
        self.get_logger().info('Task Planner Node ready.')

        self.current_parsed_command = None
        self.current_detected_objects = {}
        self.task_in_progress = False

    def command_callback(self, msg):
        self.current_parsed_command = json.loads(msg.data)
        self.get_logger().info(f'Task Planner received command: {self.current_parsed_command}')
        if not self.task_in_progress:
            self.execute_task()

    def objects_callback(self, msg):
        self.current_detected_objects = json.loads(msg.data)
        # self.get_logger().info(f'Task Planner received objects: {self.current_detected_objects}')
        if self.current_parsed_command and not self.task_in_progress:
            self.execute_task()

    def execute_task(self):
        if not self.current_parsed_command or not self.current_detected_objects:
            return

        self.task_in_progress = True
        intent = self.current_parsed_command["intent"]
        obj = self.current_parsed_command["object"]
        src = self.current_parsed_command["source"]
        dest = self.current_parsed_command["destination"]

        self.get_logger().info(f"Executing task: {intent} {obj} from {src} to {dest}")

        # Simulate actions
        actions = []
        
        # Navigate to source
        if src in self.current_detected_objects:
            src_pose = self.current_detected_objects[src]["pose"]
            actions.append({"type": "navigate", "target_pose": src_pose})
        
        # Pick object
        if obj in self.current_detected_objects:
            obj_pose = self.current_detected_objects[obj]["pose"]
            actions.append({"type": "pick", "target_object_pose": obj_pose})
        
        # Navigate to destination
        if dest in self.current_detected_objects:
            dest_pose = self.current_detected_objects[dest]["pose"]
            actions.append({"type": "navigate", "target_pose": dest_pose})
        
        # Place object
        actions.append({"type": "place", "target_location": dest_pose})

        for action in actions:
            action_msg = String()
            action_msg.data = json.dumps(action)
            self.action_publisher.publish(action_msg)
            self.get_logger().info(f"Published action: {action_msg.data}")
            time.sleep(2) # Simulate action duration

        self.get_logger().info("Task completed!")
        self.task_in_progress = False
        self.current_parsed_command = None # Reset for next command

def main(args=None):
    rclpy.init(args=args)
    node = TaskPlannerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()