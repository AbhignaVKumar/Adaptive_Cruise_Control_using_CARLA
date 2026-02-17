"""This file is the main controller file.

Here, you will design the controller for your for the adaptive cruise control system.
"""

from mp1_simulator.simulator import Observation, Mode
from typing import Tuple


# NOTE: Very important that the class name remains the same
class Controller:
    def __init__(self, distance_threshold: float):
        self.distance_threshold = distance_threshold
        self.response_time = 0.1
        self.delay = 0.1

    def run_step(self, obs: Observation) -> Tuple[float, Mode]:
        """This is the main run step of the controller.

        Here, you will have to read in the observations `obs`, process it, and output an
        acceleration value and the operation mode.
        
        The acceleration value must be some value between -10.0 and 10.0.

        For the operation mode output True when "following" and False when "cruising".

        Note that the acceleration value is really some control input that is used
        internally to compute the throttle an brake values of the car.

        Below is some example code where the car just outputs the control value 10.0
        """

        ego_velocity = obs.ego_velocity
        desired_speed = obs.desired_speed
        dist_to_lead = obs.distance_to_lead
        
        accel = (desired_speed - ego_velocity) / self.response_time
        # Clip acceleration to valid range
        accel = max(-10.0, min(10.0, accel))
        
        achievable_velocity = ego_velocity + accel * (self.response_time + self.delay)
        achievable_distance = achievable_velocity * (0.1) + 0.5 * accel * (0.1**2)

        if achievable_velocity == 0:
            accel *= 1.75
        if dist_to_lead - (achievable_velocity+1) * achievable_distance > self.distance_threshold:
            mode = Mode.CRUISING
        else:
            # Car too close, make sure follow at safe distance 
            mode = Mode.FOLLOWING
            accel = -10.0  

        # Clip acceleration to valid range
        accel = max(-10.0, min(10.0, accel))

        return accel, mode
