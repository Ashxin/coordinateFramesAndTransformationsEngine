import numpy as np
import matplotlib.pyplot as plt

#rotation matrix turns a vector without changing its length
def rotation_matrix(theta):
    return np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta),  np.cos(theta)]
    ])
#test case is given below
# theta = np.pi / 2  # 90 degrees
# v = np.array([1, 0])
# print(rotation_matrix(theta) @ v)

#coordinate frame class
class Frame2D:
    def __init__(self, x, y, theta):
        self.x = x
        self.y = y
        self.theta = theta

#test case
# robot = Frame2D(2, 1, np.pi/4)
# print(robot.x, robot.y, robot.theta)

#vector transformation(from robot to world)
def transform_vector(v_robot, frame):
    R = rotation_matrix(frame.theta)
    t = np.array([frame.x, frame.y])
    return R @ v_robot + t

#test case
# robot = Frame2D(2, 1, np.pi/2)  # 90 degrees
# v_robot = np.array([1, 0])     # 1 unit forward

# v_world = transform_vector(v_robot, robot)
# print(v_world)

#visualization 
def plot_frames_and_vectors(frame, v_robot):
    origin_world = np.array([0, 0])
    origin_robot = np.array([frame.x, frame.y])

    R = rotation_matrix(frame.theta)

    # Robot axes in world frame
    x_axis = R @ np.array([1, 0])
    y_axis = R @ np.array([0, 1])

    # Transformed vector
    v_world = transform_vector(v_robot, frame)

    plt.figure()
    plt.axhline(0)
    plt.axvline(0)

    # World frame
    plt.quiver(0, 0, 1, 0, color='black', scale=5)
    plt.quiver(0, 0, 0, 1, color='black', scale=5)

    # Robot frame
    plt.quiver(origin_robot[0], origin_robot[1],
               x_axis[0], x_axis[1], color='blue', scale=5)
    plt.quiver(origin_robot[0], origin_robot[1],
               y_axis[0], y_axis[1], color='blue', scale=5)

    # Vectors
    plt.quiver(origin_robot[0], origin_robot[1],
               v_robot[0], v_robot[1], color='green', scale=5)

    plt.quiver(0, 0,
               v_world[0], v_world[1], color='red', scale=5)

    plt.gca().set_aspect('equal')
    plt.grid()
    plt.xlim(-1, 5)
    plt.ylim(-1, 5)
    plt.show()

robot = Frame2D(2, 1, 0)
v_robot = np.array([0.5, 0.5])

plot_frames_and_vectors(robot, v_robot)
