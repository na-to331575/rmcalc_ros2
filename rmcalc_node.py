cat << 'EOF' > rmcalc_ros2/rmcalc_node.py
# SPDX-FileCopyrightText: 2026 Nitta Nanato
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


def calc_1rm(weight: float, reps: int) -> float:
    """O'Conner法で推定1RMを計算する。"""
    if weight <= 0 or reps <= 0:
        raise ValueError('重量と回数は正の数で指定してください')
    if reps == 1:
        return round(weight, 1)
    return round(weight * (1.0 + reps / 40.0), 1)


def format_result(weight: float, reps: int) -> str:
    """1RMと目的別おすすめ重量の文字列を生成する。"""
    rm = calc_1rm(weight, reps)
    strength = round(rm * 0.85, 1)
    hypertrophy = round(rm * 0.75, 1)
    endurance = round(rm * 0.65, 1)
    return (
        f'1RM: {rm:.1f} kg '
        f'(筋力85%: {strength:.1f} kg, '
        f'筋肥大75%: {hypertrophy:.1f} kg, '
        f'持久力65%: {endurance:.1f} kg)'
    )


class RmCalcNode(Node):
    def __init__(self):
        super().__init__('rmcalc_node')
        self.pub = self.create_publisher(String, 'rm_result', 10)
        self.sub = self.create_subscription(
            String, 'workout_input', self.callback, 10
        )

    def callback(self, msg: String):
        parts = msg.data.strip().split()
        if len(parts) != 2:
            self.get_logger().warning(
                f'無効な入力形式です（"重量 回数" で送信してください）: "{msg.data}"'
            )
            return

        try:
            weight = float(parts[0])
            reps = int(parts[1])
            result_text = format_result(weight, reps)
        except ValueError as e:
            self.get_logger().warning(f'入力エラー: {e}')
            return

        out_msg = String()
        out_msg.data = result_text
        self.pub.publish(out_msg)
        self.get_logger().info(result_text)


def main():
    rclpy.init()
    node = RmCalcNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
EOF
