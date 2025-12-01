import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # 获取配置文件路径
    config_file = os.path.join(
        get_package_share_directory('autopartol_robot'),
        'config',
        'partol_config.yaml'
    )
    
    speaker_node = Node(
        package='autopartol_robot',
        executable='speaker',
        name='speaker',
        output='screen',
    )
    
    partol_node = Node(
        package='autopartol_robot',
        executable='partol_node',
        name='partol_node',
        parameters=[config_file],
        output='screen',
    )
    
    return LaunchDescription([
        speaker_node,
        partol_node,
    ])
