![HandY Choi · Robotics and computer vision. A synthetic terrain profile highlights one cross-section in orange.](assets/terrain.svg)

I build software that turns camera images and LiDAR scans into maps and 3D scenes. I’m studying how robots can use those measurements to decide which terrain they can cross.

Try the [Seoul flood preview](https://vincentchoi33.github.io/address-to-digital-twin-mvp/) with the built-in sample, or [explore synthetic terrain masks](https://vincentchoi33.github.io/neoterrain-map/). Both demos have Korean controls.

### From sensor data to a scene

| Project | What happens to the data |
| :--- | :--- |
| [LiDAR preprocessing](https://github.com/VincentChoi33/lidar-pointcloud-preprocessing) | Use IMU measurements to bring points from a moving scanner into the same frame, then filter the cloud. |
| [ROS 2 stereo segmentation](https://github.com/VincentChoi33/ros2-stereo-segmentation) | Align two camera streams, stitch the views and label the resulting panorama with Mask2Former. |
| [Gaussian splatting](https://github.com/VincentChoi33/gaussian-splatting-pipeline) | Select frames, recover camera poses, train a scene and export a compressed PLY with a processing report. |

### Maps and image restoration

- **[Terrain masks](https://github.com/VincentChoi33/neoterrain-map)** · Turn satellite imagery into GeoJSON regions that distinguish likely obstacles from uncertain terrain.
- **[Address to digital twin](https://github.com/VincentChoi33/address-to-digital-twin-mvp)** · Build a 3D scene from a Korean address and inspect the source of each layer. The flood preview uses accelerated rainfall for demonstration.
- **[Reflection removal](https://github.com/VincentChoi33/diffusion-reflection-removal)** · Compare two pretrained methods on [95 image pairs across three datasets](https://github.com/VincentChoi33/diffusion-reflection-removal/blob/main/docs/benchmarks/2026-04-17-benchmark-report.md) under the same evaluation procedure.

[How the terrain graphic works](terrain.py) · A synthetic height field sampled along 44 cross-sections.
