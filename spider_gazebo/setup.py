from glob import glob
from setuptools import find_packages, setup
import os

package_name = 'spider_gazebo'
share_directory = os.path.join('share', package_name)

data_files = [
    ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
    (share_directory, ['package.xml']),
    (os.path.join(share_directory, 'config'), glob('config/*')),
    (os.path.join(share_directory, 'launch'), glob('launch/*')),
    (os.path.join(share_directory, 'urdf'), glob('urdf/*.urdf.xacro')),
    (os.path.join(share_directory, 'worlds'), glob('worlds/*.sdf')),

]

# Recursively install models/textures
for root, dirs, files in os.walk('models'):
    if files:
        install_dir = os.path.join(
            'share', package_name, root
        )
        data_files.append((
            install_dir,
            [os.path.join(root, f) for f in files]
        ))

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files = data_files,
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Gabriel Minton',
    maintainer_email='gminton07@gmail.com',
    description='Gazebo simulations for the spider robot',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
