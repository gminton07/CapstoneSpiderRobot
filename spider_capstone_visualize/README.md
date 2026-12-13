# Spider Capstone Visualize
Nodes to draw extra RViz visualizations

## Nodes
- joint_trajectory_plot
- leg_3_joint_node
  - Shows workspace envelope for a 3-joint leg. We played with vozel points and convex meshes. Features hard-coded forward kinematics with Prototype mesh measurements
- leg_2_joint_node
  - A relic from when we tested having 2 joints per leg instead of 3. This shows the leg's workspace envelope in that case. It is more a curved surface than a volume
