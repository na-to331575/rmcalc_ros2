cat << 'EOF' > test/test.bash
#!/bin/bash
# SPDX-FileCopyrightText: 2026 Nitta Nanato
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

cd "$dir/ros2_ws"
source /opt/ros/jazzy/setup.bash
source install/setup.bash

# バックグラウンドでノードを起動
ros2 run rmcalc_ros2 rmcalc_node > /tmp/rmcalc_node.log 2>&1 &
NODE_PID=$!
sleep 2

# 結果を1回だけ受信するサブスクライバーを起動
timeout 10 ros2 topic echo --once /rm_result > /tmp/rmcalc_out.log 2>&1 &
ECHO_PID=$!
sleep 2

# 入力を1回送信
ros2 topic pub --once /workout_input std_msgs/msg/String "{data: '60 10'}"

# 受信完了を待つ
wait $ECHO_PID
kill $NODE_PID 2>/dev/null || true

cat /tmp/rmcalc_out.log
grep -q "1RM: 75.0 kg" /tmp/rmcalc_out.log || exit 1
echo "TEST PASSED"
EOF
chmod +x test/test.bash 
