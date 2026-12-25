import matplotlib.pyplot as plot
import numpy as np
import matplotlib

matplotlib.use('TkAgg')

# Constants PV = nRT
no_particles = 100   # no-of-moles (n)
container_size = 10  # volume of container (V)
time_steps = 1000
particles_speed = 0.1  # N(1/2)mv² =(3/2)NkT for N particles

# Initial position and speed
position = np.random.rand(no_particles, 2)* container_size
velocity = np.random.rand(no_particles, 2)* particles_speed

# Plotting
fig, ax = plot.subplots()
scatter = ax.scatter(position[:, 0], position[:, 1], marker = 'o')
ax.set_xlim(0, container_size)
ax.set_ylim(0, container_size)
plot.gca().set_aspect('equal', adjustable='box')

# Simulation Loop
collision_arr = []
for step in range(time_steps):
    no_collision = 0
    position += velocity
    for i in range(no_particles):
        for j in range(2):
            if position[i,j] < 0 or position[i,j] > container_size:
                # Collision occurs
                velocity[i,j] *= -1
                no_collision += 1

    collision_arr = np.append(collision_arr,no_collision)
    print(f"Number of collisions: {no_collision} - on average : {np.average(collision_arr):.2f}", end = '\r')


    if not plot.fignum_exists(fig.number):
        break

    scatter.set_offsets(position)
    plot.pause(0.001)

plot.show()

