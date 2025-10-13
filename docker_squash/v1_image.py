import hashlib
import os
import random
import shutil

from docker_squash.image import Image


class V1Image(Image):
    FORMAT = 'v1'

    def _generate_image_id(self):
        """Generate a random image ID for the squashed image"""
        return hashlib.sha256(str(random.random()).encode('utf-8')).hexdigest()[:12]

    def _before_squashing(self):
        """Prepare for squashing - create necessary directories"""
        # Create the squashed layer directory if it doesn't exist
        os.makedirs(self.squashed_dir, exist_ok=True)

    def _squash(self):
        """Squash the layers by combining their tar files"""
        import tarfile
        
        # Create a new tar file for the squashed layer
        squashed_tar_path = os.path.join(self.squashed_dir, 'layer.tar')
        
        with tarfile.open(squashed_tar_path, 'w') as squashed_tar:
            # Add files from each layer to be squashed
            for layer_id in self.layers_to_squash:
                layer_tar_path = os.path.join(self.image_dir, layer_id, 'layer.tar')
                if os.path.exists(layer_tar_path):
                    with tarfile.open(layer_tar_path, 'r') as layer_tar:
                        for member in layer_tar.getmembers():
                            if member.isfile():
                                file_obj = layer_tar.extractfile(member)
                                if file_obj:
                                    squashed_tar.addfile(member, file_obj)

    def _update_squashed_layer_metadata(self, old_json_file, squashed_dir):
        """Update the JSON metadata for the squashed layer"""
        import json
        
        # Read the original JSON metadata
        with open(old_json_file, 'r') as f:
            metadata = json.load(f)
        
        # Update the metadata for the squashed layer
        # Remove parent reference since this is now a base layer
        if 'parent' in metadata:
            del metadata['parent']
        
        # Update the layer ID
        metadata['id'] = os.path.basename(squashed_dir)
        
        # Write the updated metadata
        new_json_file = os.path.join(squashed_dir, 'json')
        with open(new_json_file, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        # Create VERSION file
        version_file = os.path.join(squashed_dir, 'VERSION')
        with open(version_file, 'w') as f:
            f.write('1.0')
