#!/usr/bin/env python
# Software License Agreement (BSD License)
#
# Copyright (c) 2009, Willow Garage, Inc.
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met:
#
#  * Redistributions of source code must retain the above copyright
#    notice, this list of conditions and the following disclaimer.
#  * Redistributions in binary form must reproduce the above
#    copyright notice, this list of conditions and the following
#    disclaimer in the documentation and/or other materials provided
#    with the distribution.
#  * Neither the name of Willow Garage, Inc. nor the names of its
#    contributors may be used to endorse or promote products derived
#    from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
# "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
# LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS
# FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE
# COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT,
# INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING,
# BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
# LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
# LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN
# ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

import unittest
from unittest.mock import Mock

from rqt_tf_tree.dotcode_tf import RosTfTreeDotcodeGenerator


class DotcodeGeneratorTest(unittest.TestCase):

    def test_generate_dotcode(self):
        yaml_data = {'frame1': {'parent': 'fr_parent',
                                'broadcaster': 'fr_broadcaster',
                                'rate': 'fr_rate',
                                'buffer_length': 'fr_buffer_length',
                                'most_recent_transform': 'fr_most_recent_transform',
                                'oldest_transform': 'fr_oldest_transform'}}
        frameClientMock = Mock()
        frameClientMock.call.return_value.frame_yaml = str(yaml_data)

        factoryMock = Mock()
        graphMock = Mock()
        timerMock = Mock()
        timerMock.now.return_value.nanoseconds = 42

        yamlmock = Mock()
        yamlmock.load.return_value = yaml_data

        factoryMock.create_dot.return_value = 'foo'
        factoryMock.get_graph.return_value = graphMock

        gen = RosTfTreeDotcodeGenerator(0)
        graph = gen.generate_dotcode(factoryMock, frameClientMock, timerMock)

        timerMock.now.assert_called_with()
        factoryMock.create_dot.assert_called_with(graphMock)

        self.assertEqual(graph, 'foo')

    def _frame(self, parent):
        return {'parent': parent,
                'broadcaster': 'broadcaster',
                'rate': 10.0,
                'buffer_length': 1.0,
                'most_recent_transform': 0.0,
                'oldest_transform': 0.0}

    def _generator(self):
        gen = RosTfTreeDotcodeGenerator(0)
        gen.dotcode_factory = Mock()
        return gen

    def test_generate_tree(self):
        gen = self._generator()
        data = {'odom': self._frame('map'), 'base_link': self._frame('odom')}
        gen.generate(data, 42.0)
        # two transforms, plus the invisible edge from the legend to the root
        edges = gen.dotcode_factory.add_edge_to_graph.call_args_list
        self.assertEqual(len(edges), 3)
        self.assertEqual(edges[-1].args[2], 'map')
        self.assertEqual(edges[-1].kwargs, {'style': 'invis'})

    def test_generate_loop(self):
        # a -> b and b -> a: there is no root, but the frames are still drawn
        gen = self._generator()
        data = {'a': self._frame('b'), 'b': self._frame('a')}
        gen.generate(data, 42.0)
        edges = gen.dotcode_factory.add_edge_to_graph.call_args_list
        self.assertEqual(len(edges), 2)
        self.assertEqual({(e.args[1], e.args[2]) for e in edges}, {('b', 'a'), ('a', 'b')})

    def test_generate_no_data(self):
        gen = self._generator()
        gen.generate({}, 42.0)
        gen.dotcode_factory.add_node_to_graph.assert_called_once()
        self.assertEqual(
            gen.dotcode_factory.add_node_to_graph.call_args.args[1], 'No tf data received')


if __name__ == '__main__':
    unittest.main()
