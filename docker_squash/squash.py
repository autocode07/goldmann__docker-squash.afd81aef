# -*- coding: utf-8 -*-

import os

from distutils.version import StrictVersion

from docker_squash.v1_image import V1Image
from docker_squash.v2_image import V2Image
from docker_squash.lib import common
from docker_squash.errors import SquashError
from docker_squash.version import version


class Squash(object):

    def __init__(self, log, image, docker=None, from_layer=None, tag=None,
        tmp_dir=None, output_path=None, load_image=True, development=False):
        """TODO: Implement this function"""
        pass

    def run(self):
        """TODO: Implement this function"""
        pass

    def squash(self, image):
        """TODO: Implement this function"""
        pass
