import type { SidebarsConfig } from '@docusaurus/plugin-content-docs';

const sidebars: SidebarsConfig = {
  mainSidebar: [
    'introduction/what-is-physical-ai',
    'introduction/why-humanoid-robots',
    'introduction/book-overview',
    {
      type: 'category',
      label: 'Module 1: ROS 2 Fundamentals',
      link: {
        type: 'generated-index',
        description: 'Learn the basics of ROS 2 for robotics.',
      },
      items: [
        'module-1-ros2/ros2-concepts',
        'module-1-ros2/setup-ros2',
        'module-1-ros2/basic-ros2-programming',
        'module-1-ros2/urdf-xacro',
      ],
    },
    {
      type: 'category',
      label: 'Module 2: Digital Twin Simulation',
      link: {
        type: 'generated-index',
        description: 'Explore simulation environments like Gazebo and Unity.',
      },
      items: [
        'module-2-digital-twin/intro-gazebo-unity',
        'module-2-digital-twin/robot-models-simulation',
        'module-2-digital-twin/simulating-sensors-actuators',
        'module-2-digital-twin/ros2-integration-simulation',
      ],
    },
    {
      type: 'category',
      label: 'Module 3: AI-Robot Brain (NVIDIA Isaac)',
      link: {
        type: 'generated-index',
        description: 'Integrate NVIDIA Isaac for advanced AI perception.',
      },
      items: [
        'module-3-ai-robot-brain/isaac-ecosystem',
        'module-3-ai-robot-brain/setup-isaac',
        'module-3-ai-robot-brain/object-detection-isaac',
        'module-3-ai-robot-brain/pose-estimation-tracking',
        'module-3-ai-robot-brain/navigation-path-planning-isaac',
      ],
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action (VLA)',
      link: {
        type: 'generated-index',
        description: 'Bridge perception and language for intuitive robot control.',
      },
      items: [
        'module-4-vla/intro-vla',
        'module-4-vla/natural-language-understanding',
        'module-4-vla/action-generation',
        'module-4-vla/vla-frameworks-apis',
        'module-4-vla/ethical-considerations',
      ],
    },
    {
      type: 'category',
      label: 'Capstone Project',
      link: {
        type: 'generated-index',
        description: 'Apply learned concepts to build a complete Humanoid AI System.',
      },
      items: [
        'capstone-project/project-overview',
        'capstone-project/system-design-integration',
        'capstone-project/implementation-steps',
        'capstone-project/testing-validation',
        'capstone-project/future-work',
      ],
    },
    {
      type: 'category',
      label: 'Appendices',
      link: {
        type: 'generated-index',
        description: 'Supplementary materials and references.',
      },
      items: [
        'appendices/ros2-cheatsheet',
        'appendices/isaac-api-reference',
        'appendices/troubleshooting-guide',
        'appendices/glossary',
      ],
    },
  ],
};

export default sidebars;
