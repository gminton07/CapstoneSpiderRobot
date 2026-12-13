# Spider Capstone Trajectory
Calculate and publish trajectory messages to the controller stack

- test_jsp
    - Calculates joint-space positions for the end effector (radians)
    - Currently uses joints from 02-stl-move.urdf for single-leg movement (can be changed for use with 4-legs)
    - Launch alongside ```view_spider.launch.py model:=02-stl-move.urdf gui:= false```
- joint_trajectory
    - This node sends a JointTrajectory message to joint_trajectory_controller_1 (front_right leg). I am trying to use kdl_py_bridge to extract the names of mobile joints for each leg (instead of hard-coding).
- BigSteppy
    - A leg gait node, sending JointTrajectory messages to joint trajectory controllers through the topic interface. Uses our functions to compute inverse kinematics and walking cycles. 
- ActionSteppy
    - ***The main leg gait node***, sending JointTrajectory messages to joint trajectory controllers through action interface. Takes input from sensor's joy_controller/auto_controller. Uses our inverse kinematics functions still. Unlike BigSteppy, ActionSteppy will cancel the leg trajectory if it receives an "IDLE" command. 
- IKSingleLeg
    - Imports link lengths and offsets from the URDF file and does inverse kinematics using the LMA solver from orocos_kdl package. Not currently in use.
