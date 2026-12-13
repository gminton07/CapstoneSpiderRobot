# Spider Capstone Sensors
Sensor nodes and related libraries

## Future
Create SDF sensor items for each sensor type (including GZ-only effort)

## Sensors
- auto_controller: Takes data from camera, imu, and ultrasonic sensors and outputs Control message for the active leg gait node
- joy_controller: Takes in joystick readings and outputs the Control message for active leg gait node.
- camera_node: Takes an image and processes it, sending result to auto_controller
- icm_node: Reads out ICM20948 data and publishes Imu9Dof message for auto_controller
- PowerLogger: Reads Pi battery status from the UPS and logs it to csv.
- Ultrasonic_node: Reads distance from ultrasonic sensor and publishes to auto_controller

## SDF
