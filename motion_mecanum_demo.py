#!/usr/bin/env python3
"""Mecanum X-config: omnidirectional motion and four wheel traces (FL, FR, RL, RR)."""

from __future__ import annotations #import annotations vsriable from _future_ module

import math 
import os

import matplotlib.pyplot as plt #import matplotlib module and bind it to a variable plt

import AuroraMR as amr #import AuroraMR module and bind it to a variable amr


os.environ.setdefault("MPLBACKEND", "Agg")

params = amr.MecanumParams(half_length_y=0.28, half_width_x=0.22, max_wheel_speed=2.5)
#impute parameters into fuction "MecanumParams" from amr module 

session = amr.MotionSession.create(
    amr.pose(0.0, 0.0, 0.0), #initial position at origin
    amr.KinematicsModel.MECANUM, # intializing function of the robot model
    dt=0.015, # initialiized the resolution of time
    mecanum=params # params variable is allocated to mecanum, the 
)

session.forward(1.0, 0.7) #move forward a distance 1.0m at angular speed of 0.7
session.turn_right(math.pi/3, 3.0)# turnright at 60 degree from y axix  clockwise direction at angular speed of 3.0 rad/s

session.strafe_right(0.8, 0.6) # slip right at a distance of 0.8m and a angularspeed of 0.6 
session.turn_left(math.pi / 3, 1.0) # turn left at 60 degree from y axix  anti clockwise at angular speed of 1.0
session.mecanum_drive_wheels(0.5, -0.2, 0.0, 0.8, duration=1.0) 
# drive each wheel at respective velocity FL O.5 FR-O.2 LR0 O.O LL 0.8 for 1.0 secs

goal = amr.pose(1.5, 0.5, math.pi / 6) # A designated position
session.drive_to_pose(goal, linear_speed=0.6, angular_speed=1.0, position_tol=0.1, angle_tol=0.12)

fig, ax = plt.subplots(figsize=(8, 8))
amr.plot_motion(session, ax=ax, show=False)
fig.savefig(os.path.join(os.path.dirname(__file__), "motion_mecanum_demo.png"), dpi=150)
print("Saved motion_mecanum_demo.png")

amr.play_motion(session, interval_ms=30, log=True, log_every_n_frames=10, show=True)


#SUGGESTIONS

 # For the mecanum_drive_wheels Method  if  adjancet diagonal wheels  FL = RR have the same velocity and FR = RL also have same velocity 
 # but the digonal wheel speed is difrent from the second diagonal wheel speed   it will cause the mecanun model robot to move in a circuar path

 #EG 
 
  # s.mecanum_drive_wheels(1.2, 0.8, 1.2, 0.8, 15.4) 



#BUGS
  # the turn_right and turn_left method does not respect the sign of the angle input, 
  #it will always turn in the same direction regardless of the sign of the angle input.

  # There is no measure to ensure the speed inputed in the method does not exceed the max speed of the wheel, which can cause unrealistic motion of the robot model.
  # For example if the max speed of the wheel is 2.5 m/s and the input speed is 3.0 m/s, it will cause the robot model to move at an unrealistic speed of 3.0 m/s 
  #  which is not realistic in real life scenerio