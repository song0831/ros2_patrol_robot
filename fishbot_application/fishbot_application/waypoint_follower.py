from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy


def main():
    rclpy.init()
    navigator = BasicNavigator()

    # 等待 Nav2 激活
    navigator.waitUntilNav2Active()

    # 构造目标点  
    goal_poses = []
    goal_pose = PoseStamped()
    goal_pose.header.frame_id = 'map'
    goal_pose.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose.pose.position.x = 2.0
    goal_pose.pose.position.y = 1.0
    goal_pose.pose.orientation.w = 1.0
    goal_poses.append(goal_pose)

    goal_pose1 = PoseStamped()
    goal_pose1.header.frame_id = 'map'
    goal_pose1.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose1.pose.position.x = 3.0
    goal_pose1.pose.position.y = 3.0
    goal_pose1.pose.orientation.w = 1.0
    goal_poses.append(goal_pose1)

    goal_pose2 = PoseStamped()
    goal_pose2.header.frame_id = 'map'
    goal_pose2.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose2.pose.position.x = -4.0
    goal_pose2.pose.position.y = -4.0
    goal_pose2.pose.orientation.w = 1.0
    goal_poses.append(goal_pose2)

    goal_pose3 = PoseStamped()
    goal_pose3.header.frame_id = 'map'
    goal_pose3.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose3.pose.position.x = -6.0
    goal_pose3.pose.position.y = 4.0
    goal_pose3.pose.orientation.w = 1.0
    goal_poses.append(goal_pose3)

    navigator.followWaypoints(goal_poses)

    # 反馈循环
    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback is not None:
            navigator.get_logger().info(
                f"路点编号: {feedback.current_waypoint} "
            )
        rclpy.spin_once(navigator, timeout_sec=0.1)

    # 任务结果
    result = navigator.getResult()
    if result == TaskResult.SUCCEEDED:
        navigator.get_logger().info('导航成功到达目标点!')
    elif result == TaskResult.CANCELED:
        navigator.get_logger().warn('导航任务被取消')
    elif result == TaskResult.FAILED:
        navigator.get_logger().error('导航失败')
    else:
        navigator.get_logger().error(f'未知结果: {result}')

    # 优雅关闭
    navigator.lifecycleShutdown()
    rclpy.shutdown()


if __name__ == '__main__':
    main()