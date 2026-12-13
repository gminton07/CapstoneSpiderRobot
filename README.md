# CapstoneSpiderRobot
Capstone project: developing quadruped spider robot

## ROS2 Package Overview
- __spider_capstone__
  - Metapackage for spider_capstone dependency packages

- __spider_capstone_bringup__
  - Configuration and launch files for main project

* __spider_capstone_description__
  - URDF robot descriptions with STL meshes

* __spider_capstone_hardware__
  - The hardware interface to work with our Servo2040 servo control board

* __spider_capstone_msgs__
  - Special message types for inter-node communication

* __spider_capstone_sensors__   
  - Where all sensor nodes/ scripts live.

* __spider_capstone_trajectory__
  - Calculate and publish trajectory messages to the controller stack
   
* __spider_capstone_visualize__
  * Nodes to draw extra RViz visualizations

* __spider_gazebo__
  * Gazebo setup/launch files

* __spider_gz_models__
  * SDF models, meshes, and textures for the simulation

* __kdl_py_bridge__
  - Exposes some classes and class methods from C++ into a Python package.

## Utilities
  * __Serial__
    - Contains all files necessary to run servo2040 motor board. We are using USB CDC communications through the serial library. There are scripts for the host- and peripheral-sides. The pimoroni micropython UF2 binary is also there for resetting the servo2040's firmware.
