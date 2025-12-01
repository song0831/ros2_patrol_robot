import math
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Pose, TransformStamped
from tf2_ros import TransformListener, Buffer
from tf_transformations import euler_from_quaternion, quaternion_from_euler
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
from autopatrol_interfaces.srv import SpeechText
from sensor_msgs.msg import Image # 消息接口
from cv_bridge import CvBridge  # 转换图像格式
import cv2  # 保存图像


class PartolNode(BasicNavigator):
    def __init__(self, node_name='partol_node'):
        super().__init__(node_name)
        self.buffer = Buffer()
        self.listener = TransformListener(self.buffer, self)
        self.declare_parameter('initial_point', [0.0, 0.0, 0.0])
        self.declare_parameter('target_points', [0.0, 0.0, 0.0, 1.0, 1.0, 1.57])
        self.declare_parameter('image_save_path', '')
        self.initial_point = self.get_parameter('initial_point').value
        self.target_points = self.get_parameter('target_points').value
        self.image_save_path = self.get_parameter('image_save_path').value

        self.speech_client = self.create_client(SpeechText, 'speak_text')
        self.cv_bridge = CvBridge()
        self.latest_image = None
        self.create_subscription(Image, '/camera_sensor/image_raw', self.image_callback, 1)

    def image_callback(self, msg):
        """
        图像回调函数,只更新最新图像(不自动保存)
        """
        try:
            cv_image = self.cv_bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
            self.latest_image = cv_image
        except Exception as e:
            self.get_logger().error(f'图像转换失败: {str(e)}')
    
    def save_current_image(self, point_index):
        """
        保存当前图像到指定路径
        """
        if self.latest_image is None:
            self.get_logger().warn('没有可用的图像')
            return
        
        if not self.image_save_path:
            self.get_logger().warn('未设置图像保存路径')
            return
        
        try:
            timestamp = int(time.time() * 1000)
            image_filename = f'{self.image_save_path}/point_{point_index}_{timestamp}.jpg'
            cv2.imwrite(image_filename, self.latest_image)
            self.get_logger().info(f'保存图像: {image_filename}')
        except Exception as e:
            self.get_logger().error(f'图像保存失败: {str(e)}')
    
    def get_pose_by_xyyaw(self, x, y, yaw):
        """
        return PoseStamped from x, y, yaw
        """
        pose = PoseStamped()
        pose.header.frame_id = 'map'
        pose.header.stamp = self.get_clock().now().to_msg()
        pose.pose.position.x = x
        pose.pose.position.y = y
        # 计算四元数
        quat = quaternion_from_euler(0, 0, yaw)
        pose.pose.orientation.x = quat[0]
        pose.pose.orientation.y = quat[1]
        pose.pose.orientation.z = quat[2]
        pose.pose.orientation.w = quat[3]
        return pose

    def init_robot_pose(self):
        """
        初始化机器人位置
        """
        x = self.initial_point[0]
        y = self.initial_point[1]
        yaw = self.initial_point[2]
        initial_pose = self.get_pose_by_xyyaw(x, y, yaw)
        self.setInitialPose(initial_pose)
        self.get_logger().info(f'初始化机器人位置: x={x}, y={y}, yaw={yaw}')

    def get_target_points(self):
        """
        获取巡逻目标点列表
        """
        target_poses = []
        num_points = len(self.target_points) // 3
        
        # 打印所有预设的巡逻点
        self.get_logger().info('='*50)
        self.get_logger().info(f'总共有 {num_points} 个巡逻目标点:')
        for i in range(num_points):
            x = self.target_points[i*3]
            y = self.target_points[i*3 + 1]
            yaw = self.target_points[i*3 + 2]
            self.get_logger().info(f'  目标点 {i+1}: x={x:.3f}, y={y:.3f}, yaw={yaw:.3f} rad ({math.degrees(yaw):.1f}°)')
            pose = self.get_pose_by_xyyaw(x, y, yaw)
            target_poses.append(pose)
        self.get_logger().info('='*50)
        return target_poses
    
    def nav_to_target_points(self):
        """
        导航到巡逻目标点
        """
        target_poses = self.get_target_points()
        for idx, pose in enumerate(target_poses):
            self.get_logger().info(f'导航到目标点 {idx+1}: x={pose.pose.position.x}, y={pose.pose.position.y}')
            self.goToPose(pose)

            # 反馈循环
            while not self.isTaskComplete():
                feedback = self.getFeedback()
                if feedback is not None:
                    self.get_logger().info(
                        f"剩余距离: {feedback.distance_remaining:.2f} m, 已耗时: {feedback.navigation_time.sec}s"
                    )
                rclpy.spin_once(self, timeout_sec=0.1)

            # 任务结果
            result = self.getResult()
            if result == TaskResult.SUCCEEDED:
                self.get_logger().info(f'成功到达目标点 {idx+1}!')
                self.speech_text(f'成功到达目标点{idx+1}')
                # 到达目标点后保存图像
                self.save_current_image(idx+1)
            elif result == TaskResult.CANCELED:
                self.get_logger().warn(f'导航任务被取消 at point {idx+1}')
                self.speech_text(f'目标点{idx+1}导航任务被取消')
            elif result == TaskResult.FAILED:
                self.get_logger().error(f'导航失败 at point {idx+1}')
                self.speech_text(f'目标点{idx+1}导航失败')
            else:
                self.get_logger().error(f'未知结果 at point {idx+1}: {result}')


    def get_current_pose(self):
        """
        获取当前机器人位姿
        """
        while rclpy.ok():
            try:
                result = self.buffer.lookup_transform('map', 'base_footprint',
                            rclpy.time.Time())
                transform = result.transform
                rotation_euler = euler_from_quaternion(
                    [transform.rotation.x,
                    transform.rotation.y,
                    transform.rotation.z,
                    transform.rotation.w]
                )
                return (transform.translation.x,
                        transform.translation.y,
                        rotation_euler[2])  # 返回x, y, yaw

            except Exception as e:
                self.get_logger().warn(f'坐标变换获取失败：原因{str(e)}')
                time.sleep(0.5)
    
    def speech_text(self, text):
        """
        调用服务朗读文本
        """
        while not self.speech_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('等待语音服务可用...')
        request = SpeechText.Request()
        request.text = text
        future = self.speech_client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        if future.result() is not None:
            response = future.result()
            if response.result == True:
                self.get_logger().info(f'朗读完成: "{text}"')
            else:
                self.get_logger().warn('朗读服务返回失败')
        else:
            self.get_logger().error('调用朗读服务失败')

def main():
    rclpy.init()
    partol = PartolNode()
    partol.get_logger().info('巡逻节点已启动')
    partol.speech_text('巡逻节点已启动')
    
    # 等待Nav2激活
    partol.waitUntilNav2Active()
    partol.get_logger().info('Nav2已激活')
    partol.speech_text('导航系统已激活')
    
    # 初始化机器人位置
    partol.init_robot_pose()
    partol.speech_text('机器人位置初始化完成')
    
    # 等待初始化完成
    partol.get_logger().info('等待定位系统稳定...')
    time.sleep(2.0)
    
    # 循环巡逻
    while rclpy.ok():
        partol.get_logger().info('开始新一轮巡逻...')
        partol.speech_text('开始新一轮巡逻')
        partol.nav_to_target_points()
        partol.get_logger().info('完成一轮巡逻')
        partol.speech_text('完成一轮巡逻')
        
    rclpy.shutdown()

