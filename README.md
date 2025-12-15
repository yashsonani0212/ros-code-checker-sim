# ROS Code Checker & Simulation Preview Tool

## Overview
This project implements a ROS 2 code validation and simulation preview pipeline.  
It accepts ROS packages, performs correctness and safety checks, and runs a simulation preview in Gazebo.

## Tech Stack
- ROS 2 Jazzy
- Gazebo Harmonic
- Python
- Flask

## Features
- Upload ROS 2 package as ZIP
- Syntax validation for Python ROS nodes
- ROS package structure checks (package.xml)
- Detection of publishers, subscribers, services, and ROS init
- Basic safety heuristics (e.g., infinite loops without sleep)
- JSON-based validation report
- Simulation execution in Gazebo
- Web-based minimal UI

## How to Run
```bash
cd ros_code_checker
python3 -m web.app
