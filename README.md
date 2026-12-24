![test](https://github.com/na-to331575/rmcalc_ros2/actions/workflows/test.yml/badge.svg)

筋トレで使用した重量と回数から, O'Conner法を用いて推定1RMと目的別のおすすめ重量を計算するROS 2パッケージです.

## 動作環境

* OS: Ubuntu 24.04
* ROS 2: Jazzy Jalisco
* 必要な外部ソフトウェア: なし (ROS 2標準の `rclpy` と `std_msgs` を使用)

## ノードとトピック

### ノード

* `rmcalc_node`
  * 重量と回数の文字列を受け取り, 推定1RMと目的別のおすすめ重量を計算して出力します.
  * 無効な形式や0以下の数値が入力された場合は, 警告ログを出して処理をスキップします.

### トピック

* サブスクライブ: `/workout_input` (`std_msgs/msg/String`)
  * 入力形式: `"重量 回数"` (例: `"60 10"`)
* パブリッシュ: `/rm_result` (`std_msgs/msg/String`)
  * 出力内容: 推定1RMおよび筋力 (85%), 筋肥大 (75%), 持久力 (65%) の目安重量

## 使い方

1. ノードを起動します.

```bash
$ ros2 run rmcalc_ros2 rmcalc_node
```
2. 別のターミナルを開き, 結果を受信する準備をします.

```bash
$ ros2 topic echo /rm_result
```
3. さらに別のターミナルを開き, 重量と回数を送信します (例: 60 kg, 10回).

```bash
$ ros2 topic pub --once /workout_input std_msgs/msg/String "{data: '60 10'}"
```
4. /rm_result を購読しているターミナルに, 以下のように出力されます.
```Plaintext
data: '1RM: 75.0 kg (筋力85%: 63.8 kg, 筋肥大75%: 56.2 kg, 持久力65%: 48.8 kg)'
```

## テスト
* 以下のテストを実行し, 計算ロジックとトピック通信が正常に動作することを確認しています.

 * 単体テスト (test/test_rmcalc.py): 1RM計算および文字列生成の検証 (正常系・異常系)

 * 通信テスト (test/test.bash): ノード起動, /workout_input 送信, /rm_result 受信の検証

```bash
# ワークスペースでビルド後に実行
cd ~/ros2_ws
pytest src/rmcalc_ros2/test/test_rmcalc.py
bash src/rmcalc_ros2/test/test.bash
```

## ライセンス
* このソフトウェアは, 3条項BSDライセンスのもとで公開されています. 詳細は LICENSE を参照してください.

* © 2026 Nitta Nanato
