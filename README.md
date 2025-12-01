<div align="center">

# 🤖 Navigation Workspace

### ROS 2 机器人导航与自动巡逻工作空间

*基于 Nav2 的智能巡逻机器人系统，支持自动导航、图像采集和语音反馈*

---

[![ROS 2](https://img.shields.io/badge/ROS_2-Humble-blue)](https://docs.ros.org/en/humble/)
[![Python](https://img.shields.io/badge/Python-3.8+-green)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-Apache_2.0-yellow)](LICENSE)

</div>

---

## 📑 目录

- [功能特性](#-功能特性)
- [功能包说明](#-功能包说明)
- [快速开始](#-快速开始)
- [使用指南](#-使用指南)
- [开发文档](#-开发文档)
- [故障排除](#-故障排除)
- [相关资源](#-相关资源)

---

## ✨ 功能特性

<table>
<tr>
<td width="50%">

**🗺️ 自动导航**
- 基于 Nav2 的智能路径规划
- 多点循环巡逻
- 实时反馈导航状态

</td>
<td width="50%">

**📷 图像采集**
- 到达目标点自动拍照
- 自定义保存路径
- 时间戳命名管理

</td>
</tr>
<tr>
<td width="50%">

**🔊 语音反馈**
- 中文语音播报
- 关键节点状态提示
- 基于 espeak-ng 引擎

</td>
<td width="50%">

**🎮 仿真环境**
- Gazebo 完整仿真
- 自定义世界模型
- ros2_control 集成

</td>
</tr>
</table>

---

## 📦 功能包说明

### 🚁 1. autopatrol_robot

> 自动巡逻机器人核心功能包

实现机器人的自动巡逻、图像采集和语音反馈功能。

<details>
<summary><b>📋 主要功能</b></summary>

- ✅ 自动巡逻导航
- ✅ 到达目标点后自动拍照保存
- ✅ 语音播报巡逻状态
- ✅ 支持多点循环巡逻

</details>

<details>
<summary><b>🔧 核心节点</b></summary>

| 节点名 | 功能描述 |
|--------|----------|
| `partol_node` | 巡逻控制节点，负责导航和图像采集 |
| `speaker` | 语音播报节点，提供文字转语音功能 |

</details>

**🚀 启动方式：**
```bash
ros2 launch autopatrol_robot partol_launch.py
```

**⚙️ 配置文件：** `autopatrol_robot/config/partol_config.yaml`
- `initial_point`: 机器人初始位置 [x, y, yaw]
- `target_points`: 巡逻目标点列表 [x1, y1, yaw1, x2, y2, yaw2, ...]
- `image_save_path`: 图像保存路径

### 📡 2. autopatrol_interfaces

> 自定义接口定义包

定义了巡逻系统所需的服务接口。

**服务定义：** `SpeechText.srv`
```python
string text      # 要播报的文本
---
bool result      # 播报是否成功
```

---

### 🤖 3. robot_description

> 机器人模型描述与仿真环境

包含机器人的 URDF/Xacro 模型文件和 Gazebo 仿真环境。

**📌 功能特性：**
- 🔹 机器人物理模型描述
- 🔹 传感器配置（激光雷达、相机等）
- 🔹 Gazebo 仿真环境
- 🔹 自定义世界文件

**🎯 启动文件：**

| Launch 文件 | 功能说明 | 启动命令 |
|------------|----------|----------|
| `display_robot.launch.py` | 在 RViz2 中可视化机器人模型 | `ros2 launch robot_description display_robot.launch.py` |
| `gazebo_sim_launch.py` | 启动 Gazebo 仿真环境 | `ros2 launch robot_description gazebo_sim_launch.py` |

**`gazebo_sim_launch.py` 会自动：**
- ✔️ 加载机器人模型到 Gazebo
- ✔️ 启动自定义世界环境（custom_room.world）
- ✔️ 启动 ros2_control 控制器
- ✔️ 配置差速驱动控制器和关节状态广播器

---

### 🗺️ 4. robot_navigation2

> Nav2 导航配置包

包含导航参数和地图文件。

**主要内容：**
- 📍 Nav2 导航参数配置
- 📍 地图文件 (maps/)
- 📍 导航算法配置（DWB、TEB 等）

**启动命令：**
```bash
ros2 launch robot_navigation2 navigation2.launch.py
```

---

### 🎯 5. robot_application

> 机器人应用场景包

包含各种应用场景的实现。

---

## 🚀 快速开始

### 📋 环境要求

| 组件 | 版本要求 |
|------|---------|
| ROS 2 | Humble / Foxy |
| Nav2 | 导航框架 |
| Gazebo | 仿真器 |
| Python | 3.8+ |

---

### 📦 Python 依赖库安装

#### 必需的 Python 库

<table>
<tr>
<td width="30%"><b>库名称</b></td>
<td width="40%"><b>功能描述</b></td>
<td width="30%"><b>安装命令</b></td>
</tr>

<tr>
<td>

**OpenCV (cv2)**

</td>
<td>

用于图像处理和保存

[📖 官方文档](https://opencv.org/) | [📦 PyPI](https://pypi.org/project/opencv-python/)

</td>
<td>

```bash
pip install opencv-python
```

</td>
</tr>

<tr>
<td>

**cv_bridge**

</td>
<td>

ROS 与 OpenCV 图像格式转换

</td>
<td>

```bash
sudo apt install \
  ros-<distro>-cv-bridge
```

</td>
</tr>

<tr>
<td>

**espeakng**

</td>
<td>

文字转语音引擎

[💻 GitHub](https://github.com/gooofy/py-espeakng) | [📦 PyPI](https://pypi.org/project/espeakng/)

</td>
<td>

```bash
sudo apt install espeak-ng
pip install espeakng
```

</td>
</tr>

<tr>
<td>

**tf_transformations**

</td>
<td>

坐标变换工具

[📦 PyPI](https://pypi.org/project/tf-transformations/)

</td>
<td>

```bash
pip install tf-transformations
```

</td>
</tr>
</table>

#### ⚡ 一键安装

```bash
# Python 包
pip install opencv-python espeakng tf-transformations

# 系统依赖（将 <distro> 替换为你的 ROS 版本，如 humble）
sudo apt install espeak-ng ros-<distro>-cv-bridge
```

---

### 🔨 编译工作空间

```bash
cd /home/song/ROS/6.navigation/navigation_ws
colcon build
source install/setup.bash
```

---

### 🎮 完整运行流程

<div align="center">

```mermaid
graph LR
    A[🎯 启动 Gazebo] --> B[🗺️ 启动 Nav2]
    B --> C[🚁 启动巡逻系统]
    style A fill:#e1f5ff
    style B fill:#fff4e1
    style C fill:#e8f5e9
```

</div>

#### 步骤 1️⃣ 启动 Gazebo 仿真环境

打开**终端 1**，启动 Gazebo 仿真：

```bash
ros2 launch robot_description gazebo_sim_launch.py
```

> 💡 **提示：** 等待 Gazebo 完全加载后再进行下一步

---

#### 步骤 2️⃣ 启动导航系统

打开**终端 2**，启动 Nav2 导航：

```bash
ros2 launch robot_navigation2 navigation2.launch.py
```

> 💡 **提示：** 确认地图和 RViz2 正常显示

---

#### 步骤 3️⃣ 启动自动巡逻系统

打开**终端 3**，启动巡逻节点：

```bash
ros2 launch autopatrol_robot partol_launch.py
```

> 🎉 **完成！** 机器人将开始自动巡逻

---

## 📘 使用指南

### ⚙️ 配置巡逻点

编辑 `autopatrol_robot/config/partol_config.yaml` 文件：

```yaml
partol_node:
  ros__parameters:
    # 初始位置 [x, y, yaw(弧度)]
    initial_point: [0.0, 0.0, 0.0]
    
    # 巡逻目标点 [x1, y1, yaw1, x2, y2, yaw2, ...]
    target_points: [
      1.0, 1.0, 1.57,    # 目标点1
      2.0, 0.0, 3.14,    # 目标点2
      1.0, -1.0, -1.57   # 目标点3
    ]
    
    # 图像保存路径（需要提前创建）
    image_save_path: '/home/song/patrol_images'
```

### 📸 图像采集功能

机器人在到达每个巡逻点后会自动拍照并保存。

**文件命名格式：**
```
point_{点编号}_{时间戳}.jpg
```

**示例：**
```
point_1_1701432567890.jpg
point_2_1701432598123.jpg
point_3_1701432625456.jpg
```

> 📁 **位置：** 图像保存在 `partol_config.yaml` 中配置的 `image_save_path` 路径

---

### 🔊 语音反馈

系统会在关键节点自动进行语音播报：

| 时机 | 播报内容 |
|------|---------|
| 🟢 启动时 | 巡逻节点启动 |
| 🟢 激活时 | 导航系统激活 |
| 🟢 初始化后 | 机器人位置初始化完成 |
| 🔵 开始巡逻 | 开始新一轮巡逻 |
| 🔵 到达目标 | 成功到达目标点 X |
| 🟢 完成巡逻 | 完成一轮巡逻 |

---

## 🛠️ 开发文档

### 📚 主要依赖

| 依赖库 | 说明 |
|--------|------|
| `rclpy` | ROS 2 Python 客户端库 |
| `nav2_simple_commander` | Nav2 简化接口 |
| `tf2_ros` | 坐标变换 |
| `cv_bridge` | ROS-OpenCV 图像转换 |
| `sensor_msgs` | 传感器消息接口 |

---

### 💻 关键功能实现

<details>
<summary><b>1️⃣ 导航控制</b></summary>

```python
# 继承 BasicNavigator 类
class PartolNode(BasicNavigator):
    def nav_to_target_points(self):
        # 使用 goToPose() 导航到目标点
        # 使用 isTaskComplete() 检查任务状态
        # 使用 getResult() 获取任务结果
```

</details>

<details>
<summary><b>2️⃣ 图像采集</b></summary>

```python
def image_callback(self, msg):
    # 订阅相机话题，实时更新最新图像
    
def save_current_image(self, point_index):
    # 在到达目标点时保存图像
```

</details>

<details>
<summary><b>3️⃣ 语音服务</b></summary>

```python
def speech_text(self, text):
    # 调用 SpeechText 服务进行语音播报
```

</details>

---

## 📝 注意事项

> ⚠️ **使用前请仔细阅读以下注意事项**

| ⚠️ 注意项 | 说明 |
|-----------|------|
| 📍 地图文件 | 使用前需确保已创建地图文件 |
| 📁 保存路径 | 图像保存路径需要提前创建，确保有写入权限 |
| 🎯 目标点 | 巡逻点坐标需要在地图可通行区域内 |
| 📐 角度单位 | yaw 角度使用弧度制，π ≈ 3.14159 |
| 🔊 语音服务 | 确保语音服务节点正常运行 |

---

## 🐛 故障排除

<details>
<summary><b>❌ 导航失败</b></summary>

- [ ] 检查地图是否正确加载
- [ ] 确认目标点在可通行区域
- [ ] 查看 Nav2 参数配置
- [ ] 检查机器人定位是否准确

</details>

<details>
<summary><b>❌ 图像保存失败</b></summary>

- [ ] 检查保存路径是否存在
- [ ] 确认有写入权限
- [ ] 查看相机话题是否正常发布
- [ ] 验证 cv_bridge 是否正确安装

</details>

<details>
<summary><b>❌ 语音播报无声音</b></summary>

- [ ] 检查 speaker 节点是否运行
- [ ] 确认音频输出设备正常
- [ ] 查看 espeak-ng 是否正确安装
- [ ] 检查系统音量设置

</details>

---

## 📄 许可证

- **autopatrol_robot**: Apache-2.0
- 其他功能包请参考各自的 LICENSE 文件

---

## 👤 维护者

<div align="center">

📧 **联系邮箱:** 1525644461@qq.com

*欢迎提交 Issue 和 Pull Request！*

</div>

---

## 🔗 相关资源

| 资源 | 链接 |
|------|------|
| 📖 ROS 2 文档 | [https://docs.ros.org/](https://docs.ros.org/) |
| 🗺️ Nav2 文档 | [https://navigation.ros.org/](https://navigation.ros.org/) |
| 🎮 Gazebo 教程 | [http://gazebosim.org/tutorials](http://gazebosim.org/tutorials) |
| 🐍 OpenCV 文档 | [https://opencv.org/](https://opencv.org/) |

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给个 Star！⭐**

*Made with ❤️ for ROS 2 Community*

</div>
# ros2_patrol_robot
# ros2_patrol_robot
# ros2_patrol_robot
# ros2_patrol_robot
# ros2_patrol_robot
# ros2_patrol_robot
# ros2_patrol_robot
