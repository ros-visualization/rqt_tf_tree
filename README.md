# rqt_tf_tree

`rqt_tf_tree` is an [rqt](https://docs.ros.org/en/rolling/p/rqt/) plugin that draws the tree of the [tf2](https://docs.ros.org/en/rolling/p/tf2/) coordinate frames being published.
For each transform it shows the average rate, the buffer length and the time stamps of the newest and oldest transform.

![rqt_tf_tree](https://raw.githubusercontent.com/ros-visualization/rqt_tf_tree/humble/doc/images/overview.png)

```console
$ ros2 run rqt_tf_tree rqt_tf_tree
```

The tree can be saved as a DOT, SVG or image file.

See the [documentation](https://docs.ros.org/en/rolling/p/rqt_tf_tree/) for the user guide and tutorials.
