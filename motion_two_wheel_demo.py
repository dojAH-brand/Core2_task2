#!/usr/bin/env python3
"""Two-wheel (v, ω) model: forward, turn, backward, drive_to_pose with dotted tire traces."""

from __future__ import annotations #import annotation from _future_module

import math 
import os

import matplotlib.pyplot as plt #import matplotlib module and bind it to a variable plt

import AuroraMR as amr #import AuroraMR module and bind it to a variable amr

os.environ.setdefault("MPLBACKEND", "Agg")

p0 = amr.pose(0.0, 0.0, 0.0) #initial position at origin
params = amr.TwoWheelParams(track_width=0.45, max_linear_speed=1.2, max_angular_speed=1.5) #impute parameters into function "TwoWheelParams" from amr module
#the distance between the two wheel is 0.45m , 
#The maximum linear speed the robot can perform is 1.2m\s
#The maximum angular speed the robot can perform is 1.5rad\s

session = amr.MotionSession.create(p0, amr.KinematicsModel.TWO_WHEEL, dt=0.015, unicycle=params) #Create seseion with position p0, robot model  TWO WHEEL,, time resolution of 0.15s and parameters of the two wheel model

session.forward(1.5, 0.6) # move forward a distance of1.5m at linear velocity of 0.6

session.turn_left(math.pi / 2, 1.0)# turn left at angle of 90 degreefrom y  axis anti clockwise at angular velocity of 1.0 rad/s

session.forward(1.0, 0.6)# move forward by a distance of 1.0m and at an linear speed of 0.6

session.backward(0.5, 0.4) #move backward by distance of 0.5m at an linear speed of 0.4 rad/s


goal = amr.pose(0.5, 2.0, math.pi / 6) # a designated position giving cordinates of x axis = 0.5 m, y axis = 2.0m, 
#and the direction where the model robot is facing is 30 degree from the y axis anti clockwise


session.drive_to_pose(goal, linear_speed=0.7, angular_speed=1.2, position_tol=0.08, angle_tol=0.08)
# Create a path and move to the designated positon "goal" 
# given the speed for linear motion as 0.7m\s 
# the angular speed for rotation as 1.2 rad\s 
# accuracy for the position (x and y axis ) is 0.08m
# accuracy for the angle in rad rotation to be 0.08 rad

fig, ax = plt.subplots(figsize=(8, 8))
amr.plot_motion(session, ax=ax, show=False)
fig.savefig(os.path.join(os.path.dirname(__file__), "motion_two_wheel_demo.png"), dpi=150)
print("Saved motion_two_wheel_demo.png, final pose:", session.pose)


amr.play_motion(session, interval_ms=30, log=True, log_every_n_frames=10, show=True)

#suggestions 
    # The robot model should be equipped with a method to stop the motion in case of emergencies (in a realistic  environment)
    # The robot should be equipped with a method to ensure the speed inputed in the method does not exceed the max speed of the wheel (linear and angular speed)



#BUGS
  # the turn_right and turn_left method does not respect the sign of the angle input, also for the angular speed input, it will always turn in the same direction regardless of the sign of the angle input and angular speed input.
  #it will always turn in the same direction regardless of the sign of the angle input.

  # There is no measure to ensure the speed inputed in the method does not exceed the max speed of the wheel, which can cause unrealistic motion of the robot model.
  # For example if the max speed of the wheel is 2.5 m/s and the input speed is 3.0 m/s, it will cause the robot model to move at an unrealistic speed of 3.0 m/s 
  #  which is not realistic in real life scenerio

