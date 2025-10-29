import bpy
import random
import os
import bpy_extras
from mathutils import Vector

output_dir_img = r"D:\Blender\Learning\dataset\Images"
output_dir_lab = r"D:\Blender\Learning\dataset\Labels"
num_images = 50

# Cottage object
obj = bpy.data.objects["house_Cube.026"]

for i in range(num_images):
    # Random position (spread around the origin)
    obj.location.x = random.uniform(-10, 10)
    obj.location.y = random.uniform(-10, 10)

    # Random rotation on Z only
    obj.rotation_euler.z = random.uniform(0, 6.28)

    # Set file path
    bpy.context.scene.render.filepath = os.path.join(output_dir_img, f"image_{i:03d}.png")

    # Render
    bpy.ops.render.render(write_still=True)
    
    scene = bpy.context.scene
    camera = bpy.context.scene.camera
    
    coords_2d = [bpy_extras.object_utils.world_to_camera_view(scene, camera, obj.matrix_world @ Vector(corner)) for corner in obj.bound_box]

    xs = [c.x for c in coords_2d]
    ys = [c.y for c in coords_2d]

    # YOLO uses normalized 0-1 coordinates
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    x_center = (min_x + max_x) / 2
    y_center = (min_y + max_y) / 2
    width = max_x - min_x
    height = max_y - min_y
    
    label_line = f"0 {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}\n" # Only 1 class
    label_path = os.path.join(output_dir_lab, f"image_{i:03d}.txt")
    with open(label_path, "w") as f:
        f.write(label_line)
