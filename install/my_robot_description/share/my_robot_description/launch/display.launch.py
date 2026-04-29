from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # Get package path
    pkg_path = get_package_share_directory('my_robot_description')
    
    # Get URDF file path
    urdf_file = os.path.join(pkg_path, 'urdf', 'my_robot_arm.urdf')

    return LaunchDescription([
        # Robot State Publisher: publishes robot_description and TF
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': open(urdf_file).read()}]
        ),
        
        # Joint State Publisher GUI: control joints with sliders
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui'
        ),
        
        # RViz2: 3D visualization
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen'
        )
    ])
