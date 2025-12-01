import rclpy
from rclpy.node import Node
from autopatrol_interfaces.srv import SpeechText
import espeakng

class Speaker(Node):
    def __init__(self):
        super().__init__('speaker')
        # 创建服务端
        self.srv = self.create_service(SpeechText, 'speak_text', self.speak_text_callback)
        self.speaker_ = espeakng.ESpeakNG()
        self.speaker_.voice = 'zh'

    def speak_text_callback(self, request, response):  # 接受请求并返回响应
        text_to_speak = request.text
        self.get_logger().info(f'正在准备朗读: "{text_to_speak}"')
        self.speaker_.say(text_to_speak, sync=True)
        response.result = True
        return response

def main():
    rclpy.init()
    speaker_node = Speaker()
    rclpy.spin(speaker_node)
    rclpy.shutdown()