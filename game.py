import cv2
import numpy as np
import random

# Window settings
WIDTH = 800
HEIGHT = 600

# Net settings
net_width = 120
net_height = 20
net_x = WIDTH // 2 - net_width // 2
net_y = HEIGHT - 50
net_speed = 25

# Object settings
objects = []
fall_speed = 4

score = 0
lives = 3

# Colors
BLUE = (255, 100, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
YELLOW = (0, 255, 255)
RED = (0, 0, 255)
BLACK = (0, 0, 0)

def create_object():
    obj_type = random.choices(
        ["fish", "goldfish", "trash"],
        weights=[75, 15, 10]
    )[0]

    return {
        "x": random.randint(30, WIDTH - 30),
        "y": -30,
        "type": obj_type
    }

# Initial objects
for _ in range(3):
    objects.append(create_object())

while True:

    frame = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

    # Ocean background
    frame[:] = (180, 120, 0)

    # Draw waves
    for i in range(0, WIDTH, 40):
        cv2.circle(frame, (i, 80), 20, (255, 180, 100), 2)

    # Draw fishing net
    cv2.rectangle(
        frame,
        (net_x, net_y),
        (net_x + net_width, net_y + net_height),
        (180, 180, 180),
        -1
    )

    # Net grid effect
    for x in range(net_x, net_x + net_width, 15):
        cv2.line(frame, (x, net_y), (x, net_y + net_height), BLACK, 1)

    for y in range(net_y, net_y + net_height, 8):
        cv2.line(frame, (net_x, y), (net_x + net_width, y), BLACK, 1)

    # Move objects
    for obj in objects[:]:

        obj["y"] += fall_speed

        color = GREEN
        points = 1

        if obj["type"] == "fish":
            color = GREEN
            points = 1

        elif obj["type"] == "goldfish":
            color = YELLOW
            points = 5

        elif obj["type"] == "trash":
            color = RED
            points = -1

        # Draw object
        cv2.circle(frame, (obj["x"], obj["y"]), 15, color, -1)
        cv2.circle(frame, (obj["x"] + 10, obj["y"]), 8, color, -1)
        cv2.line(
            frame,
            (obj["x"] - 15, obj["y"]),
            (obj["x"] - 25, obj["y"] - 10),
            color,
            3
        )
        cv2.line(
            frame,
            (obj["x"] - 15, obj["y"]),
            (obj["x"] - 25, obj["y"] + 10),
            color,
            3
        )

        # Catch detection
        if (
            net_x <= obj["x"] <= net_x + net_width and
            net_y <= obj["y"] <= net_y + net_height
        ):

            score += points

            if obj["type"] == "trash":
                lives -= 1

            objects.remove(obj)
            objects.append(create_object())

        # Missed object
        elif obj["y"] > HEIGHT:

            if obj["type"] != "trash":
                lives -= 1

            objects.remove(obj)
            objects.append(create_object())

    # Difficulty increase
    if score > 0 and score % 10 == 0:
        fall_speed = min(15, 5 + score // 10)

    # HUD
    cv2.putText(
        frame,
        f"Score: {score}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        WHITE,
        2
    )

    cv2.putText(
        frame,
        f"Lives: {lives}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        WHITE,
        2
    )

    cv2.putText(
        frame,
        "Fishing Master",
        (WIDTH // 2 - 120, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        WHITE,
        3
    )

    cv2.imshow("Fishing Master", frame)

    key = cv2.waitKey(20) & 0xFF

    # Controls
    if key == ord('a'):
        net_x -= net_speed

    elif key == ord('d'):
        net_x += net_speed

    elif key == ord('q'):
        break

    net_x = max(0, min(WIDTH - net_width, net_x))

    # Game Over
    if lives <= 0:

        gameover = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

        cv2.putText(
            gameover,
            "GAME OVER",
            (220, 250),
            cv2.FONT_HERSHEY_SIMPLEX,
            2,
            RED,
            4
        )

        cv2.putText(
            gameover,
            f"Final Score: {score}",
            (250, 330),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            WHITE,
            2
        )

        cv2.imshow("Fishing Master", gameover)
        cv2.waitKey(3000)
        break

cv2.destroyAllWindows()