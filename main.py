import pygame
import sys
import heapq

pygame.init()

# === Constants ===
TILE_SIZE = 30
VISION_RADIUS = 3
FPS = 10
speed_increase_interval = 3000
last_speed_increase_time = pygame.time.get_ticks()

# === Difficulty Settings ===
difficulty_speeds = {
    "easy": 0.3,
    "normal": 0.5,
    "hard": 0.7
}
selected_difficulty = "normal"
fog_enabled = False
fog_triggered = False
fog_start_time = None


# === Maze & Cameras ===
maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
     1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0,
     0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0,
     1, 0, 0, 0, 1, 0, 1, 0, 1, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0,
     0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0,
     1, 1, 1, 1, 1, 1, 1, 0, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0,
     1, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0,
     1, 1, 1, 0, 1, 1, 1, 0, 1, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0,
     0, 0, 0, 0, 0, 0, 1, 0, 1, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0,
     1, 1, 0, 0, 1, 1, 1, 0, 1, 1],
    [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0,
     1, 0, 1, 0, 1, 0, 0, 0, 1, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0,
     1, 0, 1, 0, 1, 0, 1, 0, 1, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0,
     0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0,
     1, 0, 1, 1, 1, 0, 1, 1, 1, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0,
     0, 0, 1, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1,
     1, 0, 1, 0, 1, 1, 1, 0, 1, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0,
     0, 0, 1, 0, 0, 0, 0, 0, 1, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
     1, 1, 1, 0, 1, 1, 1, 0, 1, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0,
     0, 0, 1, 0, 0, 0, 1, 0, 1, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0,
     1, 1, 1, 0, 1, 1, 1, 0, 0, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
     0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0,
     1, 0, 1, 1, 1, 0, 1, 0, 1, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0,
     1, 0, 1, 0, 0, 0, 1, 0, 1, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0,
     1, 0, 0, 1, 0, 0, 1, 0, 1, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1,
     1, 0, 0, 0, 1, 0, 1, 0, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
     1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]
cameras = [
    (0, 17), (0, 12), (0, 7), (0, 5), (0, 18),
    (4, 5), (4, 9), (4, 21), (4, 17), (4, 13),
    (8, 8), (8, 19), (7, 21), (6, 7), (6, 1),
    (10, 19), (10, 11), (11, 7), (10, 22), (10, 3),
    (14, 9), (12, 5), (13, 13), (12, 10), (14, 10),
    (16, 0), (16, 19), (16, 7), (16, 16), (16, 21),
    (18, 2), (18, 11), (18, 1), (20, 11), (18, 10),
    (22, 9), (22, 19), (21, 3), (22, 11), (22, 15),
    (24, 1), (24, 21), (24, 15), (26, 7), (25, 1),
    (27, 13), (28, 17), (28, 7), (28, 19), (27, 17),
    (30, 7), (31, 9), (30, 11), (30, 13), (32, 10),
    (33, 17), (35, 1), (34, 10), (34, 4), (34, 9),
    (36, 11), (38, 1), (36, 4), (36, 14), (38, 9),
    (40, 1), (39, 17), (40, 3), (39, 5), (40, 13),
    (44, 7), (46, 9), (47, 1), (47, 8), (47, 7),
    (47, 15), (47, 20), (44, 17), (47, 14), (46, 13),
    (47, 17), (39, 21), (47, 19), (46, 20), (47, 16),
    (46, 17), (45, 22), (39, 22), (43, 19), (46, 18),
    (42, 19), (46, 22), (40, 22), (45, 19), (41, 20),
    (2, 23), (44, 23), (9, 23), (35, 23), (10, 23),
    (18, 23), (16, 23), (43, 23), (26, 23), (1, 23),
    (39, 23), (6, 23), (31, 23)
]

GRID_WIDTH = len(maze[0])
GRID_HEIGHT = len(maze)
WIDTH = GRID_WIDTH * TILE_SIZE
HEIGHT = GRID_HEIGHT * TILE_SIZE

player_pos = [1, 1]
guard_pos = [10, 9]
EXIT_POS = (45, 23)
guard_path = []
bfs_path = []
dfs_path = []
last_seen_pos = None
guard_speed = difficulty_speeds[selected_difficulty]
guard_move_accumulator = 0.0

game_state = "menu"

# Pygame Setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Escape")
fog_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
clock = pygame.time.Clock()
font = pygame.font.SysFont("Minecraft", 18, bold=True)


# === Drawing Functions ===
def draw_maze():
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            color = (255, 255, 255) if maze[y][x] == 0 else (0, 0, 0)
            rect = pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            pygame.draw.rect(screen, color, rect)


def draw_exit():
    pygame.draw.rect(screen, (0, 255, 0),
                     pygame.Rect(EXIT_POS[0] * TILE_SIZE, EXIT_POS[1] * TILE_SIZE, TILE_SIZE, TILE_SIZE))


def draw_player():
    pygame.draw.rect(screen, (50, 50, 255),
                     pygame.Rect(player_pos[0] * TILE_SIZE, player_pos[1] * TILE_SIZE, TILE_SIZE, TILE_SIZE))


def draw_guard():
    pygame.draw.rect(screen, (255, 165, 0),
                     pygame.Rect(guard_pos[0] * TILE_SIZE, guard_pos[1] * TILE_SIZE, TILE_SIZE, TILE_SIZE))


def draw_player_label():
    label = font.render("YOU", True, (255, 255, 255))
    padding = 4
    w = label.get_width() + padding * 2
    h = label.get_height() + padding * 2
    x = player_pos[0] * TILE_SIZE + TILE_SIZE // 2 - w // 2
    y = player_pos[1] * TILE_SIZE - h - 4
    tag_bg = pygame.Surface((w, h), pygame.SRCALPHA)
    tag_bg.fill((0, 0, 0, 200))
    screen.blit(tag_bg, (x, y))
    screen.blit(label, (x + padding, y + padding))


def draw_guard_label():
    label = font.render("GUARD", True, (255, 255, 255))
    padding = 4
    w = label.get_width() + padding * 2
    h = label.get_height() + padding * 2
    x = guard_pos[0] * TILE_SIZE + TILE_SIZE // 2 - w // 2
    y = guard_pos[1] * TILE_SIZE - h - 4
    tag_bg = pygame.Surface((w, h), pygame.SRCALPHA)
    tag_bg.fill((0, 0, 0, 200))
    screen.blit(tag_bg, (x, y))
    screen.blit(label, (x + padding, y + padding))


def draw_guard_path():
    for (x, y) in guard_path:
        pygame.draw.rect(screen, (255, 200, 0), (x * TILE_SIZE + 6, y * TILE_SIZE + 6, TILE_SIZE - 12, TILE_SIZE - 12))


def draw_bfs_path(path):
    for (x, y) in path:
        pygame.draw.rect(screen, (0, 0, 255), (x * TILE_SIZE + 2, y * TILE_SIZE + 2, TILE_SIZE - 4, TILE_SIZE - 4))


def draw_dfs_path(path):
    for (x, y) in path:
        pygame.draw.rect(screen, (160, 0, 160), (x * TILE_SIZE + 4, y * TILE_SIZE + 4, TILE_SIZE - 8, TILE_SIZE - 8))


def draw_camera_beams():
    for cx, cy in cameras:
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            for i in range(1, 3):
                nx, ny = cx + dx * i, cy + dy * i
                if 0 <= nx < GRID_WIDTH and 0 <= ny < GRID_HEIGHT and maze[ny][nx] == 0:
                    pygame.draw.rect(screen, (255, 100, 100), (nx * TILE_SIZE, ny * TILE_SIZE, TILE_SIZE, TILE_SIZE))
                else:
                    break


def draw_fog():
    fog_surface.fill((100, 100, 100, 255))  # gray background
    px, py = player_pos
    center_x = px * TILE_SIZE + TILE_SIZE // 2
    center_y = py * TILE_SIZE + TILE_SIZE // 2
    radius = VISION_RADIUS * TILE_SIZE + TILE_SIZE // 2

    # Draw transparent circle for vision
    pygame.draw.circle(fog_surface, (0, 0, 0, 0), (center_x, center_y), radius)

    # Also reveal the exit
    ex, ey = EXIT_POS
    ex_center = ex * TILE_SIZE + TILE_SIZE // 2
    ey_center = ey * TILE_SIZE + TILE_SIZE // 2
    pygame.draw.circle(fog_surface, (0, 0, 0, 0), (ex_center, ey_center), TILE_SIZE)

    screen.blit(fog_surface, (0, 0))


def draw_menu():
    screen.fill((0, 0, 0))
    title = font.render("MAZE ESCAPE", True, (255, 255, 255))
    prompt = font.render("Press ENTER to Start or ESC to Quit", True, (180, 180, 180))
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 2 - 60))
    screen.blit(prompt, (WIDTH // 2 - prompt.get_width() // 2, HEIGHT // 2))
    pygame.display.flip()


def draw_difficulty_select():
    screen.fill((0, 0, 0))
    title = font.render("SELECT DIFFICULTY", True, (255, 255, 255))
    easy = font.render("1 - Easy", True, (100, 255, 100))
    normal = font.render("2 - Normal", True, (255, 255, 100))
    hard = font.render("3 - Hard", True, (255, 100, 100))
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 2 - 100))
    screen.blit(easy, (WIDTH // 2 - easy.get_width() // 2, HEIGHT // 2 - 30))
    screen.blit(normal, (WIDTH // 2 - normal.get_width() // 2, HEIGHT // 2))
    screen.blit(hard, (WIDTH // 2 - hard.get_width() // 2, HEIGHT // 2 + 30))
    pygame.display.flip()


def draw_win_screen():
    screen.fill((0, 0, 0))
    title = font.render("YOU ESCAPED!", True, (0, 255, 0))
    prompt = font.render("Press ENTER to Restart or ESC to Quit", True, (180, 180, 180))
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 2 - 60))
    screen.blit(prompt, (WIDTH // 2 - prompt.get_width() // 2, HEIGHT // 2))
    pygame.display.flip()


def draw_game_over():
    screen.fill((0, 0, 0))
    title = font.render("GAME OVER", True, (255, 50, 50))
    prompt = font.render("Press ENTER to Restart or ESC to Quit", True, (180, 180, 180))
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 2 - 60))
    screen.blit(prompt, (WIDTH // 2 - prompt.get_width() // 2, HEIGHT // 2))
    pygame.display.flip()


def can_move(x, y):
    return 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT and maze[y][x] == 0


def astar(start, goal):
    def heuristic(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    frontier = [(0, start)]
    came_from = {}
    cost_so_far = {start: 0}
    while frontier:
        _, current = heapq.heappop(frontier)
        if current == goal:
            break
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = current[0] + dx, current[1] + dy#(x-1,y+0)
            if can_move(nx, ny):
                new_cost = cost_so_far[current] + 1
                next_pos = (nx, ny)
                if next_pos not in cost_so_far or new_cost < cost_so_far[next_pos]:
                    cost_so_far[next_pos] = new_cost
                    priority = new_cost + heuristic(goal, next_pos)
                    heapq.heappush(frontier, (priority, next_pos))
                    came_from[next_pos] = current
    path, current = [], goal
    while current != start:
        if current in came_from:
            path.append(current)
            current = came_from[current]
        else:
            return []
    path.reverse()
    return path


def bfs(start, goal):
    from collections import deque
    queue = deque([start])
    came_from = {start: None}

    while queue:
        current = queue.popleft()
        if current == goal:
            break
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = current[0] + dx, current[1] + dy
            next_pos = (nx, ny)
            if can_move(nx, ny) and next_pos not in came_from:
                queue.append(next_pos)
                came_from[next_pos] = current

    path = []
    current = goal
    while current != start:
        if current in came_from:
            path.append(current)
            current = came_from[current]
        else:
            return []
    path.reverse()
    return path


def dfs(start, goal):
    stack = [start]
    came_from = {start: None}

    while stack:
        current = stack.pop()
        if current == goal:
            break
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = current[0] + dx, current[1] + dy
            next_pos = (nx, ny)
            if can_move(nx, ny) and next_pos not in came_from:
                stack.append(next_pos)
                came_from[next_pos] = current

    path = []
    current = goal
    while current != start:
        if current in came_from:
            path.append(current)
            current = came_from[current]
        else:
            return []
    path.reverse()
    return path


def camera_sees_player():
    px, py = player_pos
    for cam_x, cam_y in cameras:
        if abs(px - cam_x) + abs(py - cam_y) <= 2:
            if line_of_sight(cam_x, cam_y, px, py):
                return (px, py)
    return None


def line_of_sight(x1, y1, x2, y2):
    if x1 == x2:
        step = 1 if y2 > y1 else -1
        for y in range(y1 + step, y2, step):
            if maze[y][x1] != 0:
                return False
        return True
    elif y1 == y2:
        step = 1 if x2 > x1 else -1
        for x in range(x1 + step, x2, step):
            if maze[y1][x] != 0:
                return False
        return True
    return False


# === Game Loop ===
running = True
while running:
    clock.tick(FPS)
    current_time = pygame.time.get_ticks()
    if current_time - last_speed_increase_time > speed_increase_interval:
        guard_speed += 0.05
        last_speed_increase_time = current_time

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_state == "menu":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_state = "difficulty_select"
                elif event.key == pygame.K_ESCAPE:
                    running = False

        elif game_state == "difficulty_select":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    selected_difficulty = "easy"
                elif event.key == pygame.K_2:
                    selected_difficulty = "normal"
                elif event.key == pygame.K_3:
                    selected_difficulty = "hard"
                else:
                    continue
                guard_speed = difficulty_speeds[selected_difficulty]
                fog_enabled = selected_difficulty == "hard"
                fog_triggered = False
                fog_start_time = pygame.time.get_ticks()
                player_pos = [1, 1]
                guard_pos = [10, 9]
                guard_path = []
                last_seen_pos = None
                game_state = "playing"

        elif game_state in ["game_over", "win"]:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_state = "difficulty_select"
                elif event.key == pygame.K_ESCAPE:
                    running = False

    if game_state == "playing":

        if fog_enabled and not fog_triggered and pygame.time.get_ticks() - fog_start_time > 5000:
            fog_triggered = True

        keys = pygame.key.get_pressed()
        dx = dy = 0
        if keys[pygame.K_LEFT]:
            dx = -1
        elif keys[pygame.K_RIGHT]:
            dx = 1
        elif keys[pygame.K_UP]:
            dy = -1
        elif keys[pygame.K_DOWN]:
            dy = 1

        new_x = player_pos[0] + dx
        new_y = player_pos[1] + dy
        if can_move(new_x, new_y) and [new_x, new_y] != player_pos:
            player_pos = [new_x, new_y]
            pygame.time.delay(80)
            if tuple(player_pos) == EXIT_POS:
                game_state = "win"

        seen = camera_sees_player()
        if seen:
            last_seen_pos = seen
            bfs_path = bfs(tuple(guard_pos), last_seen_pos)
            dfs_path = dfs(tuple(guard_pos), last_seen_pos)
            guard_path = astar(tuple(guard_pos), last_seen_pos)

        guard_move_accumulator += guard_speed
        while guard_move_accumulator >= 1.0:
            if guard_path:
                guard_pos[0], guard_pos[1] = guard_path.pop(0)
                if guard_pos == player_pos:
                    game_state = "game_over"
                    break
            elif last_seen_pos:
                guard_path = astar(tuple(guard_pos), last_seen_pos)
            guard_move_accumulator -= 1.0

        # If guard finished chasing and reached the last seen position, clear paths
        if not guard_path:
            bfs_path = []
            dfs_path = []

        if tuple(player_pos) == tuple(guard_pos):
            game_state = "game_over"

    if game_state == "menu":
        draw_menu()
    elif game_state == "difficulty_select":
        draw_difficulty_select()
    elif game_state == "game_over":
        draw_game_over()
    elif game_state == "win":
        draw_win_screen()
    elif game_state == "playing":
        screen.fill((255, 255, 255))
        draw_maze()
        draw_camera_beams()
        draw_bfs_path(bfs_path)  # BFS = blue
        draw_dfs_path(dfs_path)  # DFS = purple
        draw_guard_path()
        draw_exit()
        draw_guard()
        draw_player()
        draw_player_label()
        draw_guard_label()
        if fog_enabled and not fog_triggered:
            time_left = max(0, 5 - (pygame.time.get_ticks() - fog_start_time) // 1000)
            countdown_label = font.render(f"Fog starts in: {time_left}", True, (255, 0, 0))
            screen.blit(countdown_label, (10, 10))

        if fog_triggered:
            draw_fog()
        pygame.display.flip()

pygame.quit()
sys.exit()
