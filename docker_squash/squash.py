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
        self.log = log
        self.image = image
        self.docker = docker
        self.from_layer = from_layer
        self.tag = tag
        self.tmp_dir = tmp_dir
        self.output_path = output_path
        self.load_image = load_image
        self.development = development

    def run(self):
        """TODO: Implement this function"""
        return self.squash(self.image)

    def squash(self, image):
        """TODO: Implement this function"""
        if self.docker is None:
            raise SquashError("Docker client is required for squashing")
        
        # Determine Docker API version to choose between V1 and V2 image handling
        try:
            docker_version = self.docker.version()['ApiVersion']
            if StrictVersion(docker_version) >= StrictVersion('1.10'):
                # Use V2 image format for newer Docker versions
                squash_impl = V2Image(self.log, self.docker, image, self.from_layer, 
                                    self.tag, self.tmp_dir, self.output_path, 
                                    self.load_image, self.development)
            else:
                # Use V1 image format for older Docker versions
                squash_impl = V1Image(self.log, self.docker, image, self.from_layer,
                                    self.tag, self.tmp_dir, self.output_path,
                                    self.load_image, self.development)
        except Exception:
            # Default to V2 if version detection fails
            squash_impl = V2Image(self.log, self.docker, image, self.from_layer,
                                self.tag, self.tmp_dir, self.output_path,
                                self.load_image, self.development)
        
        return squash_impl.squash()
