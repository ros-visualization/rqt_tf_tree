Tutorials
=========

Each tutorial uses several terminals.
Source your ROS 2 installation in each new terminal.

The tutorials use a small Python script that publishes the frames of a fake
mobile robot, so no robot or simulator is needed.

.. contents::
   :local:

Viewing the frames of a robot
-----------------------------

1. Save this script as ``fake_robot_tf.py``.
   It publishes static transforms for the map, a laser and a camera, and a
   moving transform from ``odom`` to ``base_link`` at 20 Hz:

   .. code-block:: python
      :caption: fake_robot_tf.py

      import math

      from geometry_msgs.msg import TransformStamped
      import rclpy
      from rclpy.node import Node
      from tf2_ros import StaticTransformBroadcaster, TransformBroadcaster


      def make_transform(stamp, parent, child, x=0.0, y=0.0, z=0.0, yaw=0.0):
          t = TransformStamped()
          t.header.stamp = stamp
          t.header.frame_id = parent
          t.child_frame_id = child
          t.transform.translation.x = x
          t.transform.translation.y = y
          t.transform.translation.z = z
          t.transform.rotation.z = math.sin(yaw / 2)
          t.transform.rotation.w = math.cos(yaw / 2)
          return t


      class FakeRobotTf(Node):

          def __init__(self):
              super().__init__('fake_robot_tf')
              now = self.get_clock().now().to_msg()
              # Frames that do not move: published once.
              self.static_broadcaster = StaticTransformBroadcaster(self)
              self.static_broadcaster.sendTransform([
                  make_transform(now, 'map', 'odom', x=1.0),
                  make_transform(now, 'base_link', 'laser', x=0.2, z=0.3),
                  make_transform(now, 'base_link', 'camera_link', x=0.25, z=0.2),
                  make_transform(now, 'camera_link', 'camera_optical_frame'),
              ])
              # The robot moves in a circle: odom -> base_link at 20 Hz.
              self.broadcaster = TransformBroadcaster(self)
              self.t = 0.0
              self.timer = self.create_timer(0.05, self.publish)

          def publish(self):
              self.t += 0.05
              self.broadcaster.sendTransform(make_transform(
                  self.get_clock().now().to_msg(), 'odom', 'base_link',
                  x=math.cos(self.t), y=math.sin(self.t), yaw=self.t + math.pi / 2))


      def main():
          rclpy.init()
          rclpy.spin(FakeRobotTf())


      if __name__ == '__main__':
          main()

2. In the first terminal, run it:

   .. code-block:: console

      $ python3 fake_robot_tf.py

3. In a second terminal, start ``rqt_tf_tree``:

   .. code-block:: console

      $ ros2 run rqt_tf_tree rqt_tf_tree

4. Press *Fit in view* (the last button on the left of the toolbar) to see the
   whole tree:

   .. image:: images/overview.png
      :alt: The tree of the fake robot: map, odom, base_link, laser,
            camera_link and camera_optical_frame.

5. Look at the label of the arrow from ``odom`` to ``base_link``.
   The average rate is about 20 Hz and the buffer length grows up to about
   10 seconds.
   The other arrows are static transforms: rate ``10000.0`` and ``0.0``
   for the rest.

6. Move the mouse over ``base_link``.
   Its parent is highlighted in blue and its children in green.

Keep both programs running for the next tutorial.

Finding a broken tree
---------------------

A typo in a frame name breaks the tree in two.
This tutorial adds a gripper with a wrong parent name and fixes it.

1. In a third terminal, publish the gripper with the parent ``base_lnk``
   instead of ``base_link``:

   .. code-block:: console

      $ ros2 run tf2_ros static_transform_publisher --x 0.5 --frame-id base_lnk --child-frame-id gripper

2. In ``rqt_tf_tree``, press *Refresh*.
   There are now two trees: ``base_lnk`` is not connected to the robot.

   .. image:: images/two_trees.png
      :alt: Two trees: the robot from map to camera_optical_frame, and a
            separate one from base_lnk to gripper.

3. Stop the gripper publisher with ``Ctrl+C`` and start it again with the
   right parent:

   .. code-block:: console

      $ ros2 run tf2_ros static_transform_publisher --x 0.5 --frame-id base_link --child-frame-id gripper

4. Press *Refresh*.
   The gripper is now a child of ``base_link``, and there is a single tree.

5. Stop all the programs with ``Ctrl+C``.

Saving the tree
---------------

The tree can be saved to share it, for example in a bug report.

1. In the first terminal, run the script of the first tutorial:

   .. code-block:: console

      $ python3 fake_robot_tf.py

2. In a second terminal, start ``rqt_tf_tree``:

   .. code-block:: console

      $ ros2 run rqt_tf_tree rqt_tf_tree

3. Press *Save as image* (the last button) and save the tree as
   ``frames.png``.
   Do the same with *Save as SVG* and ``frames.svg``, and with
   *Save as DOT* and ``frames.dot``.

4. The DOT file is a text file that Graphviz can turn into other formats.
   In the second terminal, stop ``rqt_tf_tree`` with ``Ctrl+C`` and
   convert the file to PDF:

   .. code-block:: console

      $ dot -Tpdf frames.dot -o frames.pdf

5. Stop the script with ``Ctrl+C``.

6. Start ``rqt_tf_tree`` again in the second terminal.
   Now nothing publishes transforms, so it shows *No tf data received*.
   Press *Load DOT* and open ``frames.dot``: the saved tree is shown again.

   .. code-block:: console

      $ ros2 run rqt_tf_tree rqt_tf_tree

7. Stop ``rqt_tf_tree`` with ``Ctrl+C``.
