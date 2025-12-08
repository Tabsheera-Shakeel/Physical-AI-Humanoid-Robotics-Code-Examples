entry_points={
    'console_scripts': [
        'stt_node = capstone_robot.stt_node:main',
        'nlu_node = capstone_robot.nlu_node:main',
        'perception_node = capstone_robot.perception_node:main',
        'task_planner_node = capstone_robot.task_planner_node:main',
        'robot_controller_node = capstone_robot.robot_controller_node:main',
    ],
},