from setuptools import find_packages, setup

package_name = 'rmcalc_ros2'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Nitta Nanato',
    maintainer_email='user@example.com',
    description='筋トレの1RMと目的別おすすめ重量を計算するROS 2パッケージ',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'rmcalc_node = rmcalc_ros2.rmcalc_node:main',
        ],
    },
)
EOFcd ~/ros2_ws/src/rmcalc_ros2
cat << 'EOF' > setup.py
from setuptools import find_packages, setup

package_name = 'rmcalc_ros2'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Nitta Nanato',
    maintainer_email='user@example.com',
    description='筋トレの1RMと目的別おすすめ重量を計算するROS 2パッケージ',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'rmcalc_node = rmcalc_ros2.rmcalc_node:main',
        ],
    },
)
EOF
