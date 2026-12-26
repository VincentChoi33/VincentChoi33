![HandY Choi · Robotics and computer vision. A synthetic terrain profile highlights one cross-section in orange.](assets/terrain.svg)

I’m a robotics and machine learning engineer in Melbourne and a PhD researcher at **Swinburne University of Technology**. I study vehicle-specific traversability, using cameras and LiDAR to estimate where a given vehicle can drive in unstructured environments.

[Watch the ROS 2 pipeline](https://github.com/VincentChoi33/ros2-stereo-segmentation#ros-2-stereo-segmentation) · [Try the flood demo](https://vincentchoi33.github.io/address-to-digital-twin-mvp/?lang=en) · [Explore the map](https://vincentchoi33.github.io/neoterrain-map/?lang=en) · [LinkedIn](https://au.linkedin.com/in/hyunyoung-choi-cv)

### From sensor data to a scene

| Project | What I built and checked |
| :--- | :--- |
| [ROS 2 stereo segmentation](https://github.com/VincentChoi33/ros2-stereo-segmentation) | I paired two camera streams, stitched the views and ran Mask2Former on the panorama. [See the camera order](https://github.com/VincentChoi33/ros2-stereo-segmentation#camera-order-and-calibration) and why a visible seam can remain. |
| [Gaussian splatting](https://github.com/VincentChoi33/gaussian-splatting-pipeline) | I connected view selection, reconstruction, training and compression. In one [recorded comparison](https://github.com/VincentChoi33/gaussian-splatting-pipeline#visual-comparison), shrinking a scene from 271 MB to 30 MB lowered PSNR by 6.73 dB. |
| [LiDAR preprocessing](https://github.com/VincentChoi33/lidar-pointcloud-preprocessing) | I used IMU data to correct motion during a scan. A [synthetic wall test](https://github.com/VincentChoi33/lidar-pointcloud-preprocessing#one-test-that-caught-a-real-timing-bug) exposed a timing error in the C++ deskew plugin. |

### Try the browser demos

- **[Seoul flood preview](https://vincentchoi33.github.io/address-to-digital-twin-mvp/?lang=en)** · Choose **Cloudburst** on the built-in scene and watch the water depth. Rainfall is accelerated for demonstration. [한국어](https://vincentchoi33.github.io/address-to-digital-twin-mvp/?lang=ko) · [Source](https://github.com/VincentChoi33/address-to-digital-twin-mvp)
- **[Terrain masks](https://vincentchoi33.github.io/neoterrain-map/?lang=en)** · Choose **Try demo**, select a synthetic shape and open **Results** to export GeoJSON. [한국어](https://vincentchoi33.github.io/neoterrain-map/?lang=ko) · [Source](https://github.com/VincentChoi33/neoterrain-map)

### Image restoration

[Reflection removal](https://github.com/VincentChoi33/diffusion-reflection-removal) compares two pretrained methods on [95 image pairs across three datasets](https://github.com/VincentChoi33/diffusion-reflection-removal/blob/main/docs/benchmarks/2026-04-17-benchmark-report.md). DAI scored higher on average, but RDNet had higher PSNR on 41 pairs.

[Technical notes in Korean](https://handy-choi.tistory.com/) · [How the banner works](terrain.py) · 44 cross-sections of a synthetic height field.
