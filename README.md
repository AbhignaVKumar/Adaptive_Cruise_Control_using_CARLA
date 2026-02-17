Adaptive Cruise Control using CARLA
=================================================

## Overview

This project implements an **Adaptive Cruise Control (ACC)** system in the **CARLA autonomous driving simulator**.  
The goal is to design a closed-loop vehicle controller that automatically adjusts throttle and braking to maintain a safe following distance from a lead vehicle while achieving a desired cruise speed.

An ego (host) car equipped with ACC typically uses a sensor such as radar to estimate the distance to the vehicle ahead in the same lane.  
The controller operates as follows:

- If the distance between the host and lead car exceeds a predefined threshold, the ego vehicle travels at the desired cruise speed `desired_speed`.  
- If the distance becomes smaller than the safe threshold `distance_threshold`, the host car reduces speed to maintain safe spacing.

The controller receives three key inputs:
- Desired cruise speed of the ego car  
- Estimated distance to the lead car  
- Ego vehicle’s current velocity  

Based on these observations, the system outputs:
1. A throttle/brake control signal (in the range `-10.0` to `10.0`)  
2. The current operating mode — either **"cruising"** or **"following"**


## Project Structure
```
csci513-miniproject1/
├── Carla.def
├── Carla.Dockerfile
├── HPC-Instructions.md
├── Makefile
├── mp1_controller
│   ├── controller.py
│   └── __init__.py
├── mp1_evaluation
│   ├── __init__.py
│   └── __main__.py
├── mp1_simulator
│   ├── __init__.py
│   ├── __main__.py
│   ├── misc.py
│   ├── render.py
│   └── simulator.py
├── test_data
├── pyproject.toml
├── README.md
├── setup.cfg
└── setup.py
```

The package is structured as a **closed-loop control system** integrating a simulated environment and controller logic:

- The `mp1_simulator` module interfaces with **CARLA** to simulate the ego and lead vehicles.  
- The `mp1_controller` module defines the control policy that governs the ego car’s throttle and braking.  
- The `mp1_evaluation` module provides a framework for analyzing controller performance and safety using **Signal Temporal Logic (STL)** monitors.

The core logic resides in `mp1_controller/controller.py`, which implements the `Controller` class.  
The `run_step()` function processes sensor observations and outputs control commands that determine the ego car’s dynamic behavior.


## Setup

This project can be run in two ways:
1. **Direct system installation**  
2. **Docker-based setup**

Both methods require a GPU.  
If you do not have a local GPU available, refer to the [HPC setup instructions](HPC-Instructions.md) for running on high-performance computing environments.

## Prerequisites

- Python ≥ 3.8  
- GNU Make  

If using **Windows**, it is recommended to use [Windows Subsystem for Linux (WSL)](https://docs.microsoft.com/en-us/windows/ai/directml/gpu-cuda-in-wsl).


### 1. Direct Installation

Install **CARLA 0.9.15** following the [official quickstart guide](https://carla.readthedocs.io/en/0.9.15/start_quickstart/).  
Ensure that you also download the [additional assets](https://carla.readthedocs.io/en/0.9.15/start_quickstart/#import-additional-assets).

> **Note:** Always verify that you are using CARLA version 0.9.15.


### 2. Docker Setup

1. Install [Docker](https://docs.docker.com/get-docker/).  
2. Install the [`nvidia-docker2`](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html#installation-guide) runtime to enable GPU acceleration.  
3. Ensure `GNU Make` is installed.  
4. Build the Docker image:  
   ```bash
   make build
   ```
   
## Installation

From the project root directory, install dependencies:

```bash
pip install -e
```

If installation fails with an error like:
```
ERROR: Could not find a version that satisfies the requirement carla==0.9.15
```
update your package manager:
```
pip install --upgrade pip  # or conda update pip
```

## Running the Simulation

The simulation requires two active terminal sessions:

### 1. Start the CARLA Server

Docker method:
```
make run-carla
```

Direct method:
```
cd /path/to/CARLA_0.9.15
./CarlaUE4.sh -RenderOffScreen
```

### 2. Launch the Controller

From the project root directory:
```
python3 -m mp1_simulator test_data/*
```

To view available controller options:
```
python3 -m mp1_simulator --help
```

Each simulation run generates:

A CSV log in the logs/ directory containing state variable traces.

A video file in the vids/ directory showing the ego vehicle’s perspective.

These outputs allow you to visualize and analyze the controller’s behavior across multiple scenarios.

## Evaluation

Controller performance is evaluated using Signal Temporal Logic (STL) to ensure compliance with safety and comfort requirements.
The evaluation process uses the RT-AMT
 library for formal trace analysis.

To evaluate all simulation traces:
```
python3 -m mp1_evaluation logs/*
```

This command automatically monitors controller behavior across runs and reports quantitative STL satisfaction metrics, providing a rigorous measure of safety and responsiveness.

## Key Features

Adaptive cruise control logic using closed-loop feedback

Integration with CARLA 0.9.15 for realistic vehicle simulation

STL-based safety and performance evaluation

GPU-enabled execution via Docker or HPC

Modular Python architecture for easy experimentation and tuning

## Future Improvements

Integration with learning-based or predictive control methods

Real-time sensor noise modeling

Reinforcement learning–based adaptive tuning of control parameters

## License

This project is released under the MIT License.
You are free to use, modify, and distribute it with attribution.
