Using rqt_tf_tree
=================

``rqt_tf_tree`` is an `rqt <https://docs.ros.org/en/rolling/p/rqt/>`_ plugin
that draws the tree of the
`tf2 <https://docs.ros.org/en/rolling/p/tf2/>`_ coordinate frames that are
being published.
It helps to check that all the frames of a robot are connected and that the
transforms arrive at the expected rate.

.. image:: images/overview.png
   :alt: rqt_tf_tree showing the frames map, odom, base_link, laser,
         camera_link and camera_optical_frame, with a label on each arrow.

How it works
------------

.. image:: images/data_flow.png
   :alt: The /tf and /tf_static topics fill a tf2 buffer. On Refresh the
         frames are read from the buffer, turned into a DOT graph and drawn
         in the window, which can be saved as a DOT, SVG or image file.

The plugin listens to the ``/tf`` and ``/tf_static`` topics from the moment it
starts, and keeps the transforms of the last 10 seconds.
The tree is drawn when the plugin starts and each time you press *Refresh*.
It is not updated automatically: press *Refresh* after starting or stopping a
node that publishes transforms.

Starting it
-----------

As a standalone window:

.. code-block:: console

   $ ros2 run rqt_tf_tree rqt_tf_tree

Or open ``rqt`` and choose :menuselection:`Plugins --> Visualization -->
TF Tree`.

The first drawing takes about one second, to give the plugin time to receive
the transforms.
If nothing is published, the window shows *No tf data received*.

Reading the tree
----------------

Each frame is an ellipse, with an arrow from the parent frame to the child
frame.
The label of each arrow describes the transform from the parent to the child:

Broadcaster
   Who published the transform.
   In ROS 2 this is always ``default_authority``, because tf2 does not keep
   the name of the node.
Average rate
   How many transforms per second are received, in Hz.
Buffer length
   How many seconds of transforms are in the buffer, up to about 10.
Most recent transform and Oldest transform
   The time stamps of the newest and the oldest transform in the buffer, in
   seconds.

Static transforms, published on ``/tf_static``, show an average rate of
``10000.0`` and ``0.0`` for the buffer length and the time stamps.

The box at the top shows the time when the tree was drawn.

When the frames do not form a single tree, the window shows several trees
side by side.
This usually means that a frame name is misspelled, or that a node that
publishes a transform is not running.
See :doc:`tutorials`.

When two nodes publish opposite transforms, for example ``a`` to ``b`` and
``b`` to ``a``, the frames form a loop, which is also drawn as such.
TF needs a tree, so one of the two transforms must be removed.

To look closer, turn the mouse wheel to zoom and drag the graph to move it.

The toolbar
-----------

.. image:: images/toolbar.png
   :alt: The toolbar with numbered buttons.

1. **Clear buffer**: forget all the transforms received so far, also the
   static ones.
   Press *Refresh* to see the result.
2. **Refresh**: draw the tree again with the transforms in the buffer.
3. **Highlight**: when the mouse is over a frame or an arrow, highlight its
   connections.
   See `Highlighting connections`_.
4. **Fit**: fit the whole tree in the window each time it is drawn.
5. **Fit in view**: fit the whole tree in the window now.
6. **Load DOT**: open a tree saved before as a DOT file.
7. **Save as DOT**: save the tree as a `Graphviz <https://graphviz.org/>`_
   DOT file.
8. **Save as SVG**: save the tree as an SVG image.
9. **Save as image**: save the tree as a PNG, JPEG, BMP or TIFF image.

The SVG and the images are saved at twice the size of the tree on screen,
whatever the zoom.

Highlighting connections
------------------------

With *Highlight* checked, move the mouse over a frame:

* the frame turns red;
* its parent and the arrow from it turn blue;
* its children and the arrows to them turn green.

.. image:: images/highlight.png
   :alt: The base_link frame in red, odom and its arrow in blue, laser and
         camera_link and their arrows in green.

Over an arrow, the arrow turns red, its parent blue and its child green.

Saved settings
--------------

The *Highlight* and *Fit* check boxes are saved with the ``rqt`` perspective
and restored the next time.
