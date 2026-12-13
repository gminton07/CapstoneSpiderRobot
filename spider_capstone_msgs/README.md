# Spider Capstone Msgs
Special message types

## Msg
- Control: High-level control data for robot movement
  - direction -- 8 cardinal directions, rotation, error
  - stop -- Immediately stop walking gait
- Imu9Dof: Message data for 9DoF ICM20948
  - Linear acceleration
  - Angular velocity
  - Magnetic field
