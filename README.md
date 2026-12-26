![HandY Choi · Robotics and computer vision. A synthetic terrain profile highlights one cross-section in orange.](assets/terrain.svg)

I’m a robotics and machine learning engineer in Melbourne and a PhD researcher at **Swinburne University of Technology**. I study vehicle-specific traversability, using cameras and LiDAR to estimate where a given vehicle can drive in unstructured environments.

[Watch the ROS 2 pipeline](https://github.com/VincentChoi33/ros2-stereo-segmentation#ros-2-stereo-segmentation) · [Drive Ridgeline](https://vincentchoi33.github.io/neoterrain-map/?lang=en&course=washboard&bump=1) · [Run Downpour](https://vincentchoi33.github.io/address-to-digital-twin-mvp/?lang=en) · [LinkedIn](https://au.linkedin.com/in/hyunyoung-choi-cv)

### From sensor data to a scene

**[ROS 2 stereo segmentation](https://github.com/VincentChoi33/ros2-stereo-segmentation)** · I stitched two camera streams and ran Mask2Former on the panorama. [See how I aligned the views](https://github.com/VincentChoi33/ros2-stereo-segmentation#camera-order-and-calibration) and why a seam can remain.

**[Gaussian splatting](https://github.com/VincentChoi33/gaussian-splatting-pipeline)** · I connected view selection, reconstruction, training and compression. In one [recorded comparison](https://github.com/VincentChoi33/gaussian-splatting-pipeline#visual-comparison), shrinking a scene from 271 MB to 30 MB lowered PSNR by 6.73 dB.

**[LiDAR preprocessing](https://github.com/VincentChoi33/lidar-pointcloud-preprocessing)** · I used IMU data to correct motion during a scan. A [synthetic wall test](https://github.com/VincentChoi33/lidar-pointcloud-preprocessing#one-test-that-caught-a-real-timing-bug) exposed a timing error in the C++ plugin. Fixing it reduced the error from 7.25 mm to under 0.1 mm on that test.

### Try the simulations

<a href="https://vincentchoi33.github.io/neoterrain-map/?lang=en&amp;course=washboard&amp;bump=1"><img width="49%" alt="Ridgeline. Inspect the four wheels as the test vehicle crosses a bump." src="https://raw.githubusercontent.com/VincentChoi33/neoterrain-map/fc8912196897cc1a41225be14eb54c3323bb15de/docs/ridgeline.jpg"></a> <a href="https://vincentchoi33.github.io/address-to-digital-twin-mvp/?lang=en&amp;scenario=divert&amp;view=street"><img width="49%" alt="Downpour. Compare a flooded street with and without a barrier." src="https://raw.githubusercontent.com/VincentChoi33/address-to-digital-twin-mvp/62ab35cdf6619ddd5a1378925feba11eb0c620f0/docs/images/downpour.jpg"></a>

**[Ridgeline](https://vincentchoi33.github.io/neoterrain-map/?lang=en)** · Does stronger damping always soften a bump? [Replay a 14 cm bump](https://vincentchoi33.github.io/neoterrain-map/?lang=en&course=washboard&trial=15&speed=24) at six speeds or [inspect synthetic LiDAR returns](https://vincentchoi33.github.io/neoterrain-map/?lang=en&camera=scan). The wheels and the virtual scanner sample the same test surface. [한국어](https://vincentchoi33.github.io/neoterrain-map/?lang=ko) · [Source](https://github.com/VincentChoi33/neoterrain-map)

**[Downpour](https://vincentchoi33.github.io/address-to-digital-twin-mvp/?lang=en)** · In this fictional district a barrier and pump lower the water on one road by 82 cm and raise it upstream by 88 cm. [See both changes at 60 seconds](https://vincentchoi33.github.io/address-to-digital-twin-mvp/?lang=en&scenario=divert&view=change) and move the pump. [한국어](https://vincentchoi33.github.io/address-to-digital-twin-mvp/?lang=ko) · [Source](https://github.com/VincentChoi33/address-to-digital-twin-mvp)

Also explore the [Paldang satellite atlas](https://vincentchoi33.github.io/neoterrain-map/atlas.html?lang=en&view=3d) and [compare inlet layouts on a Seoul block](https://vincentchoi33.github.io/address-to-digital-twin-mvp/block.html?lang=en&layout=change).

### Image restoration

[Reflection removal](https://github.com/VincentChoi33/diffusion-reflection-removal) compares two pretrained methods on [95 image pairs across three datasets](https://github.com/VincentChoi33/diffusion-reflection-removal/blob/main/docs/benchmarks/2026-04-17-benchmark-report.md). DAI scored higher on average, but RDNet had higher PSNR on 41 pairs.

[Technical notes in Korean](https://handy-choi.tistory.com/) · [How the banner works](terrain.py) · 44 cross-sections of a synthetic height field.
