from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy


def main():
    rclpy.init()
    navigator = BasicNavigator()

    # 等待 Nav2 激活
    navigator.waitUntilNav2Active()

    # 构造目标点
    goal_pose = PoseStamped()
    goal_pose.header.frame_id = 'map'
    goal_pose.header.stamp = navigator.get_clock().now().to_msg()
    goal_pose.pose.position.x = 2.0
    goal_pose.pose.position.y = 1.0
    goal_pose.pose.orientation.w = 1.0

    navigator.get_logger().info('发送导航目标 (2.0, 1.0) ...')
    navigator.goToPose(goal_pose)

    # 反馈循环
    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback is not None:
            navigator.get_logger().info(
                f"剩余距离: {feedback.distance_remaining:.2f} m, 已耗时: {feedback.navigation_time.sec}s"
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
