import carla
import time

client = carla.Client("localhost", 2000)
client.set_timeout(5.0)

world = client.get_world()
blueprints = world.get_blueprint_library()

# --- Spawn Ego Vehicle ---
vehicle_bp = blueprints.filter("vehicle.lincoln.mkz_2017")[0]
spawn_point = world.get_map().get_spawn_points()[0]

ego = world.try_spawn_actor(vehicle_bp, spawn_point)
if ego is None:
    raise RuntimeError("Ego vehicle could not be spawned!")

print("Ego vehicle spawned with ID:", ego.id)

# --- Attach First-Person Camera ---
camera_bp = blueprints.find("sensor.camera.rgb")
camera_bp.set_attribute("image_size_x", "1280")
camera_bp.set_attribute("image_size_y", "720")
camera_bp.set_attribute("fov", "90")

# Driver viewpoint (slightly in front of the head)
cam_transform = carla.Transform(
    carla.Location(x=0.3, y=0.0, z=1.5),       # position relative to ego
    carla.Rotation(pitch=0, yaw=0, roll=0)     # looking forward
)

camera = world.spawn_actor(camera_bp, cam_transform, attach_to=ego)

print("Camera attached with ID:", camera.id)

# Optional: NOT saving frames to disk (keeps simulation fast)
# To enable saving, uncomment the line below:
# camera.listen(lambda image: image.save_to_disk("_camera/%06d.png" % image.frame))

# --- Move spectator camera so you see the ego vehicle ---
spectator = world.get_spectator()
spectator.set_transform(ego.get_transform())

print("Spectator moved to ego. Ego + camera are active.")

# Keep script alive so camera stays active
while True:
    world.wait_for_tick()
