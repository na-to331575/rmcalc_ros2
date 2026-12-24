#!/bin/bash
# SPDX-FileCopyrightText: 2026 Nitta Nanato
# SPDX-License-Identifier: BSD-3-Clause

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WS_DIR="$(cd "$SCRIPT_DIR/../../.." && pwd)"

cd "$WS_DIR"
source /opt/ros/jazzy/setup.bash
source "$WS_DIR/install/setup.bash"

# バックグラウンドでノードを起動
ros2 run rmcalc_ros2 rmcalc_node > /tmp/rmcalc_node.log 2>&1 &
NODE_PID=$!
sleep 3

# 結果を1回だけ受信するサブスクライバーを起動
timeout 15 ros2 topic echo --once /rm_result > /tmp/rmcalc_out.log 2>&1 &
ECHO_PID=$!
sleep 3

# 入力を1回送信
timeout 15 ros2 topic pub --once -w 1 /workout_input std_msgs/msg/String "{data: '60 10'}"

# 受信完了を待つ
wait $ECHO_PID || true
kill $NODE_PID 2>/dev/null || true

echo "=== node log ==="
cat /tmp/rmcalc_node.log
echo "=== echo out ==="
cat /tmp/rmcalc_out.log

grep -q "1RM: 75.0 kg" /tmp/rmcalc_out.log
echo "TEST PASSED"
