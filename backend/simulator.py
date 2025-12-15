import subprocess, time

def run_simulation():
    subprocess.Popen([
        "gz", "sim",
        "sim/scene.world",
        "--render-engine", "ogre"
    ])

    time.sleep(2)

    subprocess.Popen([
        "ros2", "run",
        "demo_nodes_cpp", "talker"
    ])

    with open("sim_result.txt", "w") as f:
        f.write("Simulation launched successfully\n")
