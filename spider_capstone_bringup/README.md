# Spider Capstone Bringup
Configuration and launch files for spider_capstone project.

## Config
- spider_capstone_contollers.yaml
    - Configure the controller manager and its controllers with given ros__parameters. Will create controllers under a namespace wildcard
        - Update_rate: Speed of controller updates (Hz)
        - Use_sim_time: Use Gazebo simulation time if given
        - Joints: Names for the joints each JointTrajectoryController uses
        - Control_interfaces: Input parameter types (position, velocity, acceleration, effort)
        - State_interfaces: Output parameter types

## Launch
- spider_capstone.launch.py
  - Python launch file for the project
  - CLI arguments
    * use_mock_hardware -- (bool, Default: false) Whether to run real or mock hardware
    * use_gui -- (bool, Default: false) Whether to launch GUI group. Not for use on headless pi. Includes: rviz2, trajectory plotter.
    * core_group -- (bool, Default: true) Whether to launch core node group. Includes: robot_state_publisher, controller_manager & controller spawners.
    * use_sensors -- (bool, Default: true) Whether to launch sensor group. Includes: camera, ICM, ultrasonic, sensor control.
    * use_joy -- (bool, Default: false) Whether to launch Joy group. Includes: joy_node, joy_controller.

- spider_capstone_launch.xml (DEPRECATED)
  - XML launch file for starting controllers and RViz

- laptop.launch.py
  - Launch things for the local machine. GUI and Joy groups available.

- pi.launch.py
  - Launch things for the robot itself. Core and Sensor groups, leg gait node available. Requires an SSH key for Pi to run smoothly.

## Python
- GUI_Launcher.py
  - Opens a GUI launcher for running the ROS2 system from another machine through SSH. Runs laptop.launch.py on the local machine and pi.launch.py on the robot. Includes: checkboxes for the CLI arguments as defined above, selector for leg gait controller, and Launch/ Stop buttons. The Pi and Local machines must be on the same subnet for proper operation.
