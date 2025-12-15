import os, zipfile, json, subprocess, shutil

def check_package(zip_path):
    report = {
        "errors": [],
        "warnings": [],
        "ros_elements": {
            "publisher": False,
            "subscriber": False,
            "service": False
        }
    }

    extract_dir = "uploaded_pkg"

    if os.path.exists(extract_dir):
        shutil.rmtree(extract_dir)

    zipfile.ZipFile(zip_path).extractall(extract_dir)

    # ---- Structure check ----
    if not os.path.exists(os.path.join(extract_dir, "package.xml")):
        report["errors"].append("Missing package.xml")

    # ---- Parse Python files ----
    for root, _, files in os.walk(extract_dir):
        for f in files:
            if f.endswith(".py"):
                file_path = os.path.join(root, f)

                # Syntax check
                result = subprocess.run(
                    ["python3", "-m", "py_compile", file_path],
                    capture_output=True
                )
                if result.returncode != 0:
                    report["errors"].append(f"Syntax error in {f}")

                text = open(file_path).read()

                # ROS detection
                if "create_publisher" in text:
                    report["ros_elements"]["publisher"] = True
                if "create_subscription" in text:
                    report["ros_elements"]["subscriber"] = True
                if "create_service" in text:
                    report["ros_elements"]["service"] = True
                if "rclpy.init" not in text:
                    report["warnings"].append("ROS init not detected")

                # Safety heuristic
                if "while True" in text and "sleep" not in text:
                    report["warnings"].append(
                        "Infinite loop without sleep detected"
                    )

    # ---- Save JSON ----
    with open("report.json", "w") as f:
        json.dump(report, f, indent=2)

    return report
