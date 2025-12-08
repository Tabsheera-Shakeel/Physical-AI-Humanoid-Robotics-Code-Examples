from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='capstone_robot',
            executable='stt_node',
            name='stt_node',
            output='screen'
        ),
        Node(
            package='capstone_robot',
            executable='nlu_node',
            name='nlu_node',
            output='screen'
        ),
        Node(
            package='capstone_robot',
            executable='perception_node',
            name='perception_node',
            output='screen'
        ),
        Node(
            package='capstone_robot',
            executable='task_planner_node',
            name='task_planner_node',
            output='screen'
        ),
        Node(
            package='capstone_robot',
            executable='robot_controller_node',
            name='robot_controller_node',
            output='screen'
        ),
    ])