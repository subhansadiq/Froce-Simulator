import pygame

pygame.init()
screen_width, screen_high = 1200, 800
screen = pygame.display.set_mode((screen_width, screen_high))
pygame.display.set_caption("Forces Simulator")
clock = pygame.time.Clock()

# === Objects ===
position_ball = pygame.Vector2(0, 0)
velocity_ball = pygame.Vector2(0, 0)
mass_ball = 1
radius = 20

# === Forces ===
gravity = pygame.Vector2(0, 10)
normal = pygame.Vector2(0, 0)
air_resistance = pygame.Vector2(0, 0)
wind = pygame.Vector2(-2, 3)
friction = pygame.Vector2(0, 0)
driving = pygame.Vector2(14, 0)
resultant_force = pygame.Vector2(0, 0)


def draw_force_arrow(surface, start, force, color):
    scale = 25  # makes vectors visible
    end = start + force * scale
    pygame.draw.line(surface, color, start, end, 4)
    pygame.draw.circle(surface, color, end, 6)

def wall_collision():
    global position_ball, velocity_ball, normal, friction

    mu = 0.2  # coefficient of friction
    restitution = 1  # bounce energy loss

    # reset each frame
    normal = pygame.Vector2(0, 0)
    friction = pygame.Vector2(0, 0)

    # --- Bottom wall ---
    if position_ball.y + radius >= screen_high:
        position_ball.y = screen_high - radius
        velocity_ball.y *= -restitution

        # normal opposes gravity
        normal = pygame.Vector2(0, -resultant_force.y)

        # friction along x-axis
        if abs(velocity_ball.x) > 0.01:
            friction_dir = -velocity_ball.x / abs(velocity_ball.x)
            friction = pygame.Vector2(friction_dir * mu * abs(normal.y), 0)
        else:
            velocity_ball.x = 0

    # --- Top wall ---
    elif position_ball.y - radius <= 0:
        position_ball.y = radius
        velocity_ball.y *= -restitution
        normal = pygame.Vector2(0, -resultant_force.y)
        if abs(velocity_ball.x) > 0.01:
            friction_dir = -velocity_ball.x / abs(velocity_ball.x)
            friction = pygame.Vector2(friction_dir * mu * abs(normal.y), 0)

    # --- Left wall ---
    if position_ball.x - radius <= 0:
        position_ball.x = radius
        velocity_ball.x *= -restitution
        normal = pygame.Vector2(-resultant_force.x, 0)
        if abs(velocity_ball.y) > 0.01:
            friction_dir = -velocity_ball.y / abs(velocity_ball.y)
            friction = pygame.Vector2(0, friction_dir * mu * abs(normal.x))
        else:
            velocity_ball.y = 0

    # --- Right wall ---
    elif position_ball.x + radius >= screen_width:
        position_ball.x = screen_width - radius
        velocity_ball.x *= -restitution
        normal = pygame.Vector2(-resultant_force.x, 0)
        if abs(velocity_ball.y) > 0.01:
            friction_dir = -velocity_ball.y / abs(velocity_ball.y)
            friction = pygame.Vector2(0, friction_dir * mu * abs(normal.x))
        else:
            velocity_ball.y = 0


# === Main Loop ===
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Collision & Contact Forces ---
    wall_collision()

    # --- Air resistance ---
    air_resistance = -0.001 * velocity_ball * velocity_ball.length()

    # --- Net Force ---
    resultant_force = gravity + normal + air_resistance + wind + friction + driving
    acc_ball = (resultant_force / mass_ball)

    # --- Motion update ---
    dt = clock.get_time() / 1000
    velocity_ball += acc_ball *dt
    position_ball += velocity_ball*dt


    # === Drawing ===
    screen.fill((30, 30, 30))
    pygame.draw.circle(screen, (100, 200, 255), position_ball, radius)

    draw_force_arrow(screen, position_ball, gravity, (255, 100, 100))        # red
    draw_force_arrow(screen, position_ball, normal, (100, 255, 100))         # green
    draw_force_arrow(screen, position_ball, air_resistance, (100, 100, 255)) # blue
    draw_force_arrow(screen, position_ball, wind, (180, 180, 180))           # gray
    draw_force_arrow(screen, position_ball, friction, (255, 255, 100))       # yellow
    draw_force_arrow(screen, position_ball, driving, (100, 255, 255))
    pygame.draw.rect(screen, (80,80,80), (0,0,screen_width,screen_high), 2)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

