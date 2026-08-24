import random, time, pygame

pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
clock = pygame.time.Clock()

title_font = pygame.font.SysFont(None, 100)
font = pygame.font.SysFont(None, 74)
menu_font = pygame.font.SysFont(None, 50)
timer_font = pygame.font.SysFont(None, 50)

# ---------------- STATES ----------------
STATE_HOME = "home"
STATE_SURVIVAL = "survival"
STATE_LEVEL_SELECT = "level_select"
STATE_LEVELS = "levels"

state = STATE_HOME


# ---------------- PLAYER ----------------
class Player():
    def __init__(self, vy, vx, h, s, x, y):
        self.vy = vy
        self.vx = vx
        self.h = h
        self.s = s
        self.x = x
        self.y = y
        self.radius = 15

    def kick(self, mouse_pos):
        dx = self.x - mouse_pos[0]# mouse pos 0 is gets the x posistion of the mouse from pygame and 1 get the y pos
        dy = self.y - mouse_pos[1]
        dist = (dx ** 2 + dy ** 2) ** 0.5
        if dist > 0:
            dx /= dist
            dy /= dist
            self.vx += dx * self.s
            self.vy += dy * self.s

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vx *= 0.98
        self.vy *= 0.98

    def hit_screen_edge(self):
        return (
            self.x - self.radius <= 0 or
            self.x + self.radius >= WIDTH or
            self.y - self.radius <= 0 or
            self.y + self.radius >= HEIGHT
        )

    def hit_walls(self, walls):
        for wall in walls:
            closest_x = max(wall.left, min(self.x, wall.right))
            closest_y = max(wall.top, min(self.y, wall.bottom))
            dist = ((self.x - closest_x) ** 2 + (self.y - closest_y) ** 2) ** 0.5
            if dist < self.radius:
                return True
        return False

    def draw(self, surface):
        pygame.draw.circle(surface, (0, 200, 255), (int(self.x), int(self.y)), self.radius)


# ---------------- PROJECTILE (Survival mode) ----------------
class Projectile():
    def __init__(self, speed=6, radius=15):
        self.radius = radius
        self.speed = speed
        side = random.choice(["left", "right", "top", "bottom"])
        if side == "left":
            self.x = -radius
            self.y = random.randint(50, HEIGHT - 50)
            self.vx, self.vy = speed, 0
        elif side == "right":
            self.x = WIDTH + radius
            self.y = random.randint(50, HEIGHT - 50)
            self.vx, self.vy = -speed, 0
        elif side == "top":
            self.x = random.randint(50, WIDTH - 50)
            self.y = -radius
            self.vx, self.vy = 0, speed
        else:
            self.x = random.randint(50, WIDTH - 50)
            self.y = HEIGHT + radius
            self.vx, self.vy = 0, -speed

    def update(self):
        self.x += self.vx
        self.y += self.vy

    def offscreen(self):
        return (self.x < -50 or self.x > WIDTH + 50 or
                self.y < -50 or self.y > HEIGHT + 50)

    def draw(self, surface):
        pygame.draw.circle(surface, (255, 200, 0), (int(self.x), int(self.y)), self.radius)

    def check_collision(self, p):
        dx = p.x - self.x
        dy = p.y - self.y
        dist = (dx ** 2 + dy ** 2) ** 0.5
        return dist < (self.radius + p.radius)


# ---------------- MAZE (Levels mode) ----------------
def build_maze1():
    w = 20
    walls = [
        pygame.Rect(WIDTH * 0.8, 200, w, 300),
        pygame.Rect(0, 400, WIDTH * 0.3, w),
        pygame.Rect(WIDTH * 0.3, 400, w, 200),
        pygame.Rect(WIDTH * 0.55, 450, WIDTH * 0.25, w),
        pygame.Rect(WIDTH * 0.55, 250, w, 200),
    ]
    return walls
def build_maze2():
    w = 20
    walls = [
         pygame.Rect(0, 500, WIDTH * 0.6, w),
         pygame.Rect(1500, 0, w, HEIGHT * 0.5),
         
         
    ]
    return walls



LEVELS = [
    { #level 1
        "walls": build_maze1(),
        "start": (60, 60),
        "end": pygame.Rect(WIDTH - 100, HEIGHT - 100, 70, 70),
        "time_limit": 30,
    },
    
    {#level 2
        "walls": build_maze2(),
        "start": (60,60),
        "end": pygame.Rect(WIDTH - 100, HEIGHT - 100, 70 , 70),
        "time_limit": 25,



    },
    
    None,  # level 3 - not made yet
    None,  # level 4 - not made yet
    None,  # level 5 - not made yet
    None,  # level 6 - not made yet
]


# ---------------- HOME SCREEN ----------------
button_w, button_h = 320, 70
survival_button = pygame.Rect(0, 0, button_w, button_h)
survival_button.center = (WIDTH // 2, HEIGHT // 2)

levels_button = pygame.Rect(0, 0, button_w, button_h)
levels_button.center = (WIDTH // 2, HEIGHT // 2 + 100)


def draw_button(rect, text, base_color, hover_color):
    mouse_pos = pygame.mouse.get_pos()
    color = hover_color if rect.collidepoint(mouse_pos) else base_color
    pygame.draw.rect(screen, color, rect, border_radius=12)
    pygame.draw.rect(screen, (255, 255, 255), rect, width=2, border_radius=12)
    label = menu_font.render(text, True, (255, 255, 255))
    label_rect = label.get_rect(center=rect.center)
    screen.blit(label, label_rect)


def draw_home():
    screen.fill((30, 30, 30))
    title = title_font.render("ball", True, (0, 200, 255))
    title_rect = title.get_rect(center=(WIDTH // 2, HEIGHT // 3))
    screen.blit(title, title_rect)

    draw_button(survival_button, "Survival Mode", (0, 130, 160), (0, 170, 210))
    draw_button(levels_button, "Levels Mode", (0, 130, 160), (0, 170, 210))

    hint_text = menu_font.render("Esc - Quit", True, (150, 150, 150))
    hint_rect = hint_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 190))
    screen.blit(hint_text, hint_rect)


# ---------------- LEVEL SELECT SCREEN ----------------
level_buttons = []
cols = 3
box_size = 140
gap = 30
grid_w = cols * box_size + (cols - 1) * gap
start_x = WIDTH // 2 - grid_w // 2
start_y = HEIGHT // 2 - box_size - gap // 2

for i in range(len(LEVELS)):
    row = i // cols
    col = i % cols
    rect = pygame.Rect(0, 0, box_size, box_size)
    rect.x = start_x + col * (box_size + gap)
    rect.y = start_y + row * (box_size + gap)
    level_buttons.append(rect)

back_button = pygame.Rect(0, 0, 200, 55)
back_button.center = (WIDTH // 2, start_y + 2 * (box_size + gap) + 60)


def draw_level_select():
    screen.fill((30, 30, 30))
    title = title_font.render("SELECT LEVEL", True, (0, 200, 255))
    title_rect = title.get_rect(center=(WIDTH // 2, HEIGHT // 6))
    screen.blit(title, title_rect)

    mouse_pos = pygame.mouse.get_pos()
    for i, rect in enumerate(level_buttons):
        unlocked = LEVELS[i] is not None
        if unlocked:
            hovering = rect.collidepoint(mouse_pos)
            color = (0, 170, 210) if hovering else (0, 130, 160)
        else:
            color = (60, 60, 60)

        pygame.draw.rect(screen, color, rect, border_radius=12)
        pygame.draw.rect(screen, (255, 255, 255), rect, width=2, border_radius=12)

        label_text = str(i + 1) if unlocked else "-"
        label = font.render(label_text, True, (255, 255, 255) if unlocked else (110, 110, 110))
        label_rect = label.get_rect(center=rect.center)
        screen.blit(label, label_rect)

    draw_button(back_button, "Back", (140, 30, 30), (180, 40, 40))


# ---------------- SURVIVAL MODE SETUP ----------------
def reset_survival():
    global s_player, s_projectiles, s_spawn_timer, s_start_time, s_game_over
    s_player = Player(vy=0, vx=0, h=100, s=8, x=WIDTH // 2, y=HEIGHT // 2)
    s_projectiles = []
    s_spawn_timer = 0
    s_start_time = time.time()
    s_game_over = False


s_player = None
s_projectiles = []
s_spawn_timer = 0
s_start_time = 0
s_game_over = False
s_spawn_interval = 60  # frames, gets faster over time


# ---------------- LEVELS MODE SETUP ----------------
def reset_level(index):
    global l_player, l_level_index, l_start_time, l_game_over, l_win
    l_level_index = index
    lvl = LEVELS[l_level_index]
    l_player = Player(vy=0, vx=0, h=100, s=6, x=lvl["start"][0], y=lvl["start"][1])
    l_start_time = time.time()
    l_game_over = False
    l_win = False


l_player = None
l_level_index = 0
l_start_time = 0
l_game_over = False
l_win = False


# ---------------- MAIN LOOP ----------------
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if state == STATE_HOME:
                    running = False
                elif state == STATE_LEVELS:
                    state = STATE_LEVEL_SELECT
                else:
                    state = STATE_HOME

            elif state == STATE_HOME:
                if event.key == pygame.K_1:
                    reset_survival()
                    state = STATE_SURVIVAL
                elif event.key == pygame.K_2:
                    state = STATE_LEVEL_SELECT

            elif state == STATE_SURVIVAL:
                if event.key == pygame.K_r and s_game_over:
                    reset_survival()

            elif state == STATE_LEVELS:
                if event.key == pygame.K_r and l_game_over:
                    reset_level(l_level_index)

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if state == STATE_HOME:
                if survival_button.collidepoint(event.pos):
                    reset_survival()
                    state = STATE_SURVIVAL
                elif levels_button.collidepoint(event.pos):
                    state = STATE_LEVEL_SELECT
            elif state == STATE_LEVEL_SELECT:
                if back_button.collidepoint(event.pos):
                    state = STATE_HOME
                else:
                    for i, rect in enumerate(level_buttons):
                        if rect.collidepoint(event.pos) and LEVELS[i] is not None:
                            reset_level(i)
                            state = STATE_LEVELS
            elif state == STATE_SURVIVAL and not s_game_over:
                s_player.kick(event.pos)
            elif state == STATE_LEVELS and not l_game_over:
                l_player.kick(event.pos)

    # ---------------- HOME ----------------
    if state == STATE_HOME:
        draw_home()

    elif state == STATE_LEVEL_SELECT:
        draw_level_select()

    # ---------------- SURVIVAL ----------------
    elif state == STATE_SURVIVAL:
        elapsed = time.time() - s_start_time

        if not s_game_over:
            s_player.update()
            if s_player.hit_screen_edge():
                s_game_over = True

            s_spawn_timer +=5
            current_interval = max(15, s_spawn_interval - int(elapsed))  # ramps up difficulty
            if s_spawn_timer >= current_interval:
                s_spawn_timer = 0
                s_projectiles.append(Projectile(speed=6 + elapsed * 0.1))

            for proj in s_projectiles[:]:
                proj.update()
                if proj.offscreen():
                    s_projectiles.remove(proj)
                elif proj.check_collision(s_player):
                    s_game_over = True

        screen.fill((30, 30, 30))
        for proj in s_projectiles:
            proj.draw(screen)
        s_player.draw(screen)

        score_text = timer_font.render(f"Survived: {elapsed:.1f}s", True, (255, 255, 255))
        screen.blit(score_text, (20, 20))

        if s_game_over:
            msg = f"YOU DIED - Survived {elapsed:.1f}s"
            text = font.render(msg, True, (255, 255, 255))
            rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40))
            screen.blit(text, rect)
            hint = menu_font.render("R - Retry    Esc - Menu", True, (200, 200, 200))
            hint_rect = hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30))
            screen.blit(hint, hint_rect)

    # ---------------- LEVELS ----------------
    elif state == STATE_LEVELS:
        lvl = LEVELS[l_level_index]
        elapsed = time.time() - l_start_time
        remaining = max(0, lvl["time_limit"] - elapsed)

        if not l_game_over:
            l_player.update()
            if l_player.hit_screen_edge() or l_player.hit_walls(lvl["walls"]):
                l_game_over = True
            elif lvl["end"].collidepoint(l_player.x, l_player.y):
                l_game_over = True
                l_win = True
            elif remaining <= 0:
                l_game_over = True

        screen.fill((30, 30, 30))
        for wall in lvl["walls"]:
            pygame.draw.rect(screen, (200, 30, 30), wall)
        pygame.draw.rect(screen, (0, 255, 100), lvl["end"])
        l_player.draw(screen)

        timer_text = timer_font.render(f"Time: {remaining:.1f}", True, (255, 255, 255))
        screen.blit(timer_text, (20, 20))
        level_text = timer_font.render(f"Level {l_level_index + 1}", True, (255, 255, 255))
        screen.blit(level_text, (20, 70))

        if l_game_over:
            if l_win:
                msg = "LEVEL COMPLETE!"
            elif remaining <= 0:
                msg = "TIME'S UP"
            else:
                msg = "YOU DIED"
            text = font.render(msg, True, (255, 255, 255))
            rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 40))
            screen.blit(text, rect)
            hint = menu_font.render("R - Retry    Esc - Level Select", True, (200, 200, 200))
            hint_rect = hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30))
            screen.blit(hint, hint_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
