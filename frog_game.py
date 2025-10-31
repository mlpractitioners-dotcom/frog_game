import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 1400
SCREEN_HEIGHT = 900
SIDEBAR_WIDTH = 250
GAME_WIDTH = SCREEN_WIDTH - SIDEBAR_WIDTH
FPS = 60

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 150, 0)
RED = (255, 0, 0)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 20
        self.speed = 5
        self.rect = pygame.Rect(x - self.size//2, y - self.size//2, self.size, self.size)
        self.last_direction_x = 0
        self.last_direction_y = -1  # Default facing up
    
    def update(self, keys):
        # Track movement direction for fire shooting
        moved = False
        
        # Movement with arrow keys - support diagonal movement
        new_dir_x, new_dir_y = 0, 0
        
        if keys[pygame.K_LEFT]:
            self.x -= self.speed
            new_dir_x = -1
            moved = True
        if keys[pygame.K_RIGHT]:
            self.x += self.speed
            new_dir_x = 1
            moved = True
        if keys[pygame.K_UP]:
            self.y -= self.speed
            new_dir_y = -1
            moved = True
        if keys[pygame.K_DOWN]:
            self.y += self.speed
            new_dir_y = 1
            moved = True
        
        # Update direction only if moving
        if moved:
            self.last_direction_x = new_dir_x
            self.last_direction_y = new_dir_y
        
        # Keep player on screen (only in game area, not sidebar)
        self.x = max(self.size//2, min(GAME_WIDTH - self.size//2, self.x))
        self.y = max(self.size//2, min(SCREEN_HEIGHT - self.size//2, self.y))
        
        # Update rect for collision detection
        self.rect.center = (self.x, self.y)
    
    def draw(self, screen):
        # Draw frog as a green circle with eyes
        pygame.draw.circle(screen, GREEN, (int(self.x), int(self.y)), self.size)
        pygame.draw.circle(screen, DARK_GREEN, (int(self.x), int(self.y)), self.size, 3)
        # Eyes
        pygame.draw.circle(screen, WHITE, (int(self.x - 6), int(self.y - 6)), 4)
        pygame.draw.circle(screen, WHITE, (int(self.x + 6), int(self.y - 6)), 4)
        pygame.draw.circle(screen, BLACK, (int(self.x - 6), int(self.y - 6)), 2)
        pygame.draw.circle(screen, BLACK, (int(self.x + 6), int(self.y - 6)), 2)

class Mosquito:
    def __init__(self, x, y, mosquito_type="normal"):
        self.x = x
        self.y = y
        self.mosquito_type = mosquito_type
        
        # Set properties based on mosquito type
        if mosquito_type == "normal":
            self.size = 8
            self.speed = 2.0
            self.health = 1
            self.color = (80, 80, 80)  # Dark gray
            self.wing_color = (200, 200, 200)  # Light gray wings
            self.exp_value = 15
            self.score_value = 10
        elif mosquito_type == "fast":
            self.size = 6
            self.speed = 3.0
            self.health = 1
            self.color = (60, 60, 60)  # Darker gray
            self.wing_color = (180, 180, 180)
            self.exp_value = 20
            self.score_value = 15
        elif mosquito_type == "tank":
            self.size = 12
            self.speed = 1.5
            self.health = 3
            self.color = (100, 80, 60)  # Brownish
            self.wing_color = (160, 140, 120)
            self.exp_value = 40
            self.score_value = 30
        elif mosquito_type == "brute":
            self.size = 14
            self.speed = 1.2
            self.health = 4
            self.color = (120, 60, 60)  # Reddish
            self.wing_color = (180, 120, 120)
            self.exp_value = 60
            self.score_value = 50
        elif mosquito_type == "runner":
            self.size = 5
            self.speed = 4.0
            self.health = 1
            self.color = (60, 100, 60)  # Greenish
            self.wing_color = (120, 160, 120)
            self.exp_value = 25
            self.score_value = 20
        elif mosquito_type == "spitter":
            self.size = 10
            self.speed = 2.2
            self.health = 2
            self.color = (100, 100, 60)  # Yellowish
            self.wing_color = (160, 160, 120)
            self.exp_value = 35
            self.score_value = 25
        elif mosquito_type == "hulk":
            self.size = 16
            self.speed = 1.0
            self.health = 8
            self.color = (60, 80, 120)  # Blueish
            self.wing_color = (120, 140, 180)
            self.exp_value = 120
            self.score_value = 80
        elif mosquito_type == "boss":
            self.size = 20
            self.speed = 0.8
            self.health = 12
            self.color = (40, 40, 40)  # Almost black
            self.wing_color = (100, 100, 100)
            self.exp_value = 200
            self.score_value = 150
        elif mosquito_type == "nightmare":
            self.size = 25
            self.speed = 0.6
            self.health = 20
            self.color = (80, 20, 80)  # Dark purple
            self.wing_color = (140, 80, 140)
            self.exp_value = 500
            self.score_value = 300
        
        self.max_health = self.health
        self.rect = pygame.Rect(x - self.size//2, y - self.size//2, self.size, self.size)
        self.on_fire = False
        self.fire_timer = 0
    
    def update(self, player_x, player_y):
        if not self.on_fire:
            # Move towards player
            dx = player_x - self.x
            dy = player_y - self.y
            distance = math.sqrt(dx*dx + dy*dy)
            
            if distance > 0:
                self.x += (dx / distance) * self.speed
                self.y += (dy / distance) * self.speed
        else:
            # Burning zombie moves randomly and dies
            self.fire_timer += 1
            self.x += random.randint(-2, 2)
            self.y += random.randint(-2, 2)
        
        # Update rect for collision detection
        self.rect.center = (int(self.x), int(self.y))
    
    def take_damage(self):
        """Take damage from fire - returns True if zombie dies"""
        self.health -= 1
        if self.health <= 0:
            self.on_fire = True
            self.fire_timer = 0
            return True
        return False
    
    def set_on_fire(self):
        self.on_fire = True
        self.fire_timer = 0
    
    def is_dead(self):
        return self.on_fire and self.fire_timer > 60  # Dies after 1 second of burning
    
    def draw(self, screen):
        if self.on_fire:
            # Draw fire particles
            for i in range(3):
                fire_x = self.x + random.randint(-6, 6)
                fire_y = self.y + random.randint(-6, 6)
                color = random.choice([RED, ORANGE, YELLOW])
                pygame.draw.circle(screen, color, (int(fire_x), int(fire_y)), random.randint(1, 3))
        
        # Draw mosquito wings (behind body)
        wing_size = max(2, self.size // 2)
        pygame.draw.ellipse(screen, self.wing_color, 
                          (self.x - wing_size, self.y - wing_size//2, wing_size, wing_size//2))
        pygame.draw.ellipse(screen, self.wing_color, 
                          (self.x, self.y - wing_size//2, wing_size, wing_size//2))
        
        # Draw mosquito body
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size//2)
        
        # Draw mosquito proboscis (needle)
        needle_length = self.size // 2
        pygame.draw.line(screen, BLACK, 
                        (self.x - needle_length, self.y), 
                        (self.x - self.size//2, self.y), 2)
        
        # Health indicator for damaged mosquitos
        if self.health < self.max_health and not self.on_fire:
            health_ratio = self.health / self.max_health
            health_bar_width = self.size * 2
            health_bar_height = 3
            health_x = self.x - health_bar_width // 2
            health_y = self.y - self.size - 6
            
            # Background
            pygame.draw.rect(screen, RED, (health_x, health_y, health_bar_width, health_bar_height))
            # Health
            pygame.draw.rect(screen, GREEN, (health_x, health_y, health_bar_width * health_ratio, health_bar_height))
        
        # Draw tiny eyes
        if self.size > 4:
            eye_size = 1
            pygame.draw.circle(screen, RED, (int(self.x - 1), int(self.y - 1)), eye_size)
            pygame.draw.circle(screen, RED, (int(self.x + 1), int(self.y - 1)), eye_size)

class FireBlast:
    def __init__(self, x, y, direction_x, direction_y, speed_mult=1.0, size_mult=1.0, range_mult=1.0, 
                 piercing=False, explosive=False, seeking=False):
        self.x = x
        self.y = y
        self.base_speed = 8
        self.speed = self.base_speed * speed_mult
        self.base_size = 5
        self.size = int(self.base_size * size_mult)
        self.range_multiplier = range_mult
        self.distance_traveled = 0
        self.max_distance = 600 * range_mult  # Base range * multiplier
        self.rect = pygame.Rect(x - self.size//2, y - self.size//2, self.size, self.size)
        
        # Special effects
        self.piercing = piercing
        self.explosive = explosive
        self.seeking = seeking
        self.hits_remaining = 3 if piercing else 1  # How many zombies it can hit
        
        # Set direction directly
        self.dx = direction_x * self.speed
        self.dy = direction_y * self.speed
    
    def update(self):
        self.x += self.dx
        self.y += self.dy
        self.distance_traveled += abs(self.dx) + abs(self.dy)
        self.rect.center = (int(self.x), int(self.y))
    
    def is_off_screen(self):
        return (self.x < 0 or self.x > GAME_WIDTH or 
                self.y < 0 or self.y > SCREEN_HEIGHT or
                self.distance_traveled > self.max_distance or
                self.hits_remaining <= 0)
    
    def draw(self, screen):
        pygame.draw.circle(screen, ORANGE, (int(self.x), int(self.y)), self.size)
        pygame.draw.circle(screen, RED, (int(self.x), int(self.y)), self.size//2)

class PowerUp:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 12
        self.rect = pygame.Rect(x - self.size//2, y - self.size//2, self.size, self.size)
        self.pulse_timer = 0
    
    def update(self):
        self.pulse_timer += 1
    
    def draw(self, screen):
        # Pulsing effect
        pulse_size = self.size + int(3 * math.sin(self.pulse_timer * 0.2))
        
        # Draw power-up as a glowing star
        pygame.draw.circle(screen, CYAN, (int(self.x), int(self.y)), pulse_size)
        pygame.draw.circle(screen, BLUE, (int(self.x), int(self.y)), pulse_size - 3)
        pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), pulse_size - 6)
        
        # Draw "+" symbol
        pygame.draw.line(screen, BLACK, (self.x - 4, self.y), (self.x + 4, self.y), 2)
        pygame.draw.line(screen, BLACK, (self.x, self.y - 4), (self.x, self.y + 4), 2)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Frog vs Mosquitos")
        self.clock = pygame.time.Clock()
        
        # Game state: 'title', 'playing', 'game_over'
        self.game_state = 'title'
        
        self.player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)
        self.mosquitos = []
        self.fire_blasts = []
        self.powerups = []
        
        self.zombie_spawn_timer = 0
        self.powerup_spawn_timer = 0
        self.score = 0
        
        # Power-up effects
        self.base_multishot_level = 1  # Base bullets from upgrades
        self.powerup_multishot_bonus = 0  # Extra bullets from power-ups
        self.multishot_timer = 0  # Timer for power-up effect
        
        # Experience and leveling system (persistent)
        self.experience = 0
        self.level = 1
        self.exp_to_next_level = 100  # EXP needed for next level
        self.pending_level_ups = 0  # Number of level ups waiting for upgrade selection
        self.total_experience = 0  # Total EXP ever gained (persistent)
        self.runs_completed = 0  # Number of runs completed
        
        # Auto-shooting system
        self.auto_shoot_timer = 0
        self.auto_shoot_delay = 30  # Shoot every 0.5 seconds at 60 FPS
        
        # Zombie spawn rate (gets faster over time - no caps!)
        self.base_zombie_spawn_delay = 120  # 2 seconds initially
        self.current_zombie_spawn_delay = self.base_zombie_spawn_delay
        self.game_time = 0  # Track total game time for spawn rate scaling
        
        # Elite zombie spawn systems
        self.elite_timers = {
            'fast': 0,
            'tank': 0,
            'brute': 0,
            'runner': 0,
            'spitter': 0,
            'hulk': 0,
            'boss': 0,
            'nightmare': 0
        }
        
        self.elite_delays = {
            'fast': 480,      # 8 seconds
            'tank': 600,      # 10 seconds
            'brute': 720,     # 12 seconds
            'runner': 360,    # 6 seconds
            'spitter': 540,   # 9 seconds
            'hulk': 1200,     # 20 seconds
            'boss': 1800,     # 30 seconds
            'nightmare': 3600 # 60 seconds
        }
        
        self.current_elite_delays = self.elite_delays.copy()
        
        # Upgrade effects (persistent across runs)
        self.bullet_speed_multiplier = 1.0
        self.bullet_size_multiplier = 1.0
        self.bullet_range_multiplier = 1.0
        self.piercing_shots = False
        self.explosive_rounds = False
        self.seeking_bullets = False
        self.double_tap = False
        self.flame_thrower = False
        
        # Persistent upgrades (carry over between runs)
        self.permanent_multishot = 1  # Base bullets that persist
        self.permanent_fire_rate = 30  # Base fire rate that persists
        self.permanent_upgrades = {
            'bullet_speed': 1.0,
            'bullet_size': 1.0,
            'bullet_range': 1.0,
            'piercing': False,
            'explosive': False,
            'seeking': False,
            'double_tap': False,
            'flame_thrower': False
        }
        
        # Upgrade options
        self.showing_upgrades = False
        self.upgrade_options = []
        
        # Font for score
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
    
    @property
    def multishot_level(self):
        """Total multishot level (base + power-up bonus)"""
        return self.base_multishot_level + self.powerup_multishot_bonus
    
    def spawn_mosquito(self, mosquito_type="normal"):
        # Spawn mosquitos at screen edges (only game area)
        side = random.randint(0, 3)
        if side == 0:  # Top
            x, y = random.randint(0, GAME_WIDTH), 0
        elif side == 1:  # Right
            x, y = GAME_WIDTH, random.randint(0, SCREEN_HEIGHT)
        elif side == 2:  # Bottom
            x, y = random.randint(0, GAME_WIDTH), SCREEN_HEIGHT
        else:  # Left
            x, y = 0, random.randint(0, SCREEN_HEIGHT)
        
        self.mosquitos.append(Mosquito(x, y, mosquito_type))
    
    def get_available_elites(self):
        """Get list of elite types available based on game time"""
        available = []
        
        # Progressive unlock based on survival time
        if self.game_time >= 300:    # 5 seconds
            available.extend(['fast', 'runner'])
        if self.game_time >= 600:    # 10 seconds
            available.extend(['tank', 'spitter'])
        if self.game_time >= 1200:   # 20 seconds
            available.append('brute')
        if self.game_time >= 2400:   # 40 seconds
            available.append('hulk')
        if self.game_time >= 3600:   # 60 seconds
            available.append('boss')
        if self.game_time >= 7200:   # 120 seconds
            available.append('nightmare')
            
        return available
    
    def spawn_powerup(self):
        # Spawn power-up at random location (not too close to edges, only in game area)
        x = random.randint(50, GAME_WIDTH - 50)
        y = random.randint(50, SCREEN_HEIGHT - 50)
        self.powerups.append(PowerUp(x, y))
    
    def handle_events(self, game_active):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False, game_active
            elif event.type == pygame.KEYDOWN:
                if self.game_state == 'title':
                    # Title screen - start game with spacebar
                    if event.key == pygame.K_SPACE:
                        self.game_state = 'playing'
                        return True, True
                elif not game_active:
                    # Game over - restart with spacebar
                    if event.key == pygame.K_SPACE:
                        self.restart_game()
                        return True, True
                elif self.showing_upgrades:
                    # Handle upgrade selection
                    if event.key == pygame.K_1 and len(self.upgrade_options) >= 1:
                        self.apply_upgrade(0)
                    elif event.key == pygame.K_2 and len(self.upgrade_options) >= 2:
                        self.apply_upgrade(1)
                    elif event.key == pygame.K_3 and len(self.upgrade_options) >= 3:
                        self.apply_upgrade(2)
        
        return True, game_active
    
    def restart_game(self):
        """Start a new run while preserving character progression"""
        # Increment runs completed
        self.runs_completed += 1
        
        # Set game state to playing
        self.game_state = 'playing'
        
        # Reset player position
        self.player = Player(GAME_WIDTH//2, SCREEN_HEIGHT//2)
        
        # Clear all game objects
        self.mosquitos = []
        self.fire_blasts = []
        self.powerups = []
        
        # Reset timers
        self.zombie_spawn_timer = 0
        self.powerup_spawn_timer = 0
        self.auto_shoot_timer = 0
        self.game_time = 0
        
        # Reset elite timers
        for elite_type in self.elite_timers:
            self.elite_timers[elite_type] = 0
        
        # Reset run-specific stats (but keep level and total EXP)
        self.score = 0
        self.current_zombie_spawn_delay = self.base_zombie_spawn_delay
        self.current_elite_delays = self.elite_delays.copy()
        
        # Reset temporary power-ups
        self.powerup_multishot_bonus = 0
        self.multishot_timer = 0
        
        # Restore permanent upgrades from previous runs
        self.base_multishot_level = self.permanent_multishot
        self.auto_shoot_delay = self.permanent_fire_rate
        self.bullet_speed_multiplier = self.permanent_upgrades['bullet_speed']
        self.bullet_size_multiplier = self.permanent_upgrades['bullet_size']
        self.bullet_range_multiplier = self.permanent_upgrades['bullet_range']
        self.piercing_shots = self.permanent_upgrades['piercing']
        self.explosive_rounds = self.permanent_upgrades['explosive']
        self.seeking_bullets = self.permanent_upgrades['seeking']
        self.double_tap = self.permanent_upgrades['double_tap']
        self.flame_thrower = self.permanent_upgrades['flame_thrower']
        
        # Close any open menus
        self.showing_upgrades = False
        self.upgrade_options = []
    
    def shoot_fire(self):
        # Shoot multiple fire blasts based on multishot level
        if self.multishot_level == 1:
            # Single shot
            fire_blast = FireBlast(self.player.x, self.player.y, 
                                 self.player.last_direction_x, 
                                 self.player.last_direction_y,
                                 self.bullet_speed_multiplier,
                                 self.bullet_size_multiplier,
                                 self.bullet_range_multiplier,
                                 self.piercing_shots,
                                 self.explosive_rounds,
                                 self.seeking_bullets)
            self.fire_blasts.append(fire_blast)
        else:
            # Multi-shot - spread pattern
            base_angle = math.atan2(self.player.last_direction_y, self.player.last_direction_x)
            spread = 0.3  # Spread angle between shots
            
            for i in range(self.multishot_level):
                # Calculate angle for each shot
                if self.multishot_level == 2:
                    angle_offset = (i - 0.5) * spread
                else:
                    angle_offset = (i - (self.multishot_level - 1) / 2) * spread
                
                shot_angle = base_angle + angle_offset
                dir_x = math.cos(shot_angle)
                dir_y = math.sin(shot_angle)
                
                fire_blast = FireBlast(self.player.x, self.player.y, dir_x, dir_y,
                                     self.bullet_speed_multiplier,
                                     self.bullet_size_multiplier,
                                     self.bullet_range_multiplier,
                                     self.piercing_shots,
                                     self.explosive_rounds,
                                     self.seeking_bullets)
                self.fire_blasts.append(fire_blast)
    
    def add_experience(self, exp_amount):
        """Add experience points and handle leveling up"""
        self.experience += exp_amount
        self.total_experience += exp_amount  # Track total EXP ever gained
        
        # Check for level up
        while self.experience >= self.exp_to_next_level:
            self.experience -= self.exp_to_next_level
            self.level += 1
            self.pending_level_ups += 1
            # Increase EXP requirement for next level (gets harder each level)
            self.exp_to_next_level = int(self.exp_to_next_level * 1.2)
            
        # Show upgrade menu if we have pending level ups
        if self.pending_level_ups > 0 and not self.showing_upgrades:
            self.show_upgrade_menu()
    
    def show_upgrade_menu(self):
        """Show upgrade options when leveling up"""
        self.showing_upgrades = True
        
        # Generate 3 random upgrade options
        all_upgrades = [
            ("Rapid Fire", "Shoot twice as fast"),
            ("Extra Bullets", "Add +1 bullet per shot"),
            ("Piercing Shots", "Bullets go through multiple zombies"),
            ("Explosive Rounds", "Bullets create fire explosions"),
            ("Seeking Bullets", "Bullets curve toward nearby zombies"),
            ("Double Tap", "Each shot fires twice"),
            ("Bullet Storm", "Add +2 bullets per shot"),
            ("Machine Gun", "Shoot 3x faster"),
            ("Flame Thrower", "Continuous fire stream")
        ]
        
        self.upgrade_options = random.sample(all_upgrades, min(3, len(all_upgrades)))
    
    def apply_upgrade(self, option_index):
        """Apply the selected upgrade and save to persistent storage"""
        upgrade_name, _ = self.upgrade_options[option_index]
        
        if upgrade_name == "Rapid Fire":
            self.auto_shoot_delay = max(5, self.auto_shoot_delay // 2)
            self.permanent_fire_rate = self.auto_shoot_delay
        elif upgrade_name == "Extra Bullets":
            self.base_multishot_level += 1
            self.permanent_multishot += 1
        elif upgrade_name == "Piercing Shots":
            self.piercing_shots = True
            self.permanent_upgrades['piercing'] = True
        elif upgrade_name == "Explosive Rounds":
            self.explosive_rounds = True
            self.permanent_upgrades['explosive'] = True
        elif upgrade_name == "Seeking Bullets":
            self.seeking_bullets = True
            self.permanent_upgrades['seeking'] = True
        elif upgrade_name == "Double Tap":
            self.double_tap = True
            self.permanent_upgrades['double_tap'] = True
        elif upgrade_name == "Bullet Storm":
            self.base_multishot_level += 2
            self.permanent_multishot += 2
        elif upgrade_name == "Machine Gun":
            self.auto_shoot_delay = max(3, self.auto_shoot_delay // 3)
            self.permanent_fire_rate = self.auto_shoot_delay
        elif upgrade_name == "Flame Thrower":
            self.flame_thrower = True
            self.auto_shoot_delay = max(2, self.auto_shoot_delay // 4)
            self.permanent_upgrades['flame_thrower'] = True
            self.permanent_fire_rate = self.auto_shoot_delay
        
        # Close upgrade menu
        self.pending_level_ups -= 1
        if self.pending_level_ups <= 0:
            self.showing_upgrades = False
            self.upgrade_options = []
        else:
            self.show_upgrade_menu()  # Show next upgrade if multiple level ups
    
    def update(self):
        # Don't update game if showing upgrades
        if self.showing_upgrades:
            return True
            
        keys = pygame.key.get_pressed()
        self.player.update(keys)
        
        # Increment game time
        self.game_time += 1
        
        # Auto-shooting system
        self.auto_shoot_timer += 1
        if self.auto_shoot_timer >= self.auto_shoot_delay:
            self.shoot_fire()
            if self.double_tap:
                # Shoot again immediately with slight delay
                self.shoot_fire()
            self.auto_shoot_timer = 0
        
        # Spawn normal zombies (rate increases over time - no cap!)
        self.zombie_spawn_timer += 1
        if self.zombie_spawn_timer >= self.current_zombie_spawn_delay:
            self.spawn_mosquito("normal")
            self.zombie_spawn_timer = 0
            
            # Gradually increase spawn rate (decrease delay) - gets 2% faster each spawn
            self.current_zombie_spawn_delay = max(1, int(self.current_zombie_spawn_delay * 0.98))
        
        # Spawn elite zombies - each type has its own timer and scaling
        available_elites = self.get_available_elites()
        for elite_type in available_elites:
            self.elite_timers[elite_type] += 1
            if self.elite_timers[elite_type] >= self.current_elite_delays[elite_type]:
                self.spawn_mosquito(elite_type)
                self.elite_timers[elite_type] = 0
                
                # Each elite type scales at different rates (with minimum delays)
                if elite_type in ['fast', 'runner']:
                    # Light elites scale quickly
                    self.current_elite_delays[elite_type] = max(30, int(self.current_elite_delays[elite_type] * 0.97))
                elif elite_type in ['tank', 'spitter', 'brute']:
                    # Medium elites scale moderately
                    self.current_elite_delays[elite_type] = max(60, int(self.current_elite_delays[elite_type] * 0.985))
                elif elite_type in ['hulk', 'boss']:
                    # Heavy elites scale slowly
                    self.current_elite_delays[elite_type] = max(120, int(self.current_elite_delays[elite_type] * 0.995))
                else:  # nightmare
                    # Nightmare scales very slowly
                    self.current_elite_delays[elite_type] = max(300, int(self.current_elite_delays[elite_type] * 0.999))
        
        # Spawn power-ups
        self.powerup_spawn_timer += 1
        if self.powerup_spawn_timer > 600:  # Spawn every 10 seconds
            self.spawn_powerup()
            self.powerup_spawn_timer = 0
        
        # Update power-up timer
        if self.multishot_timer > 0:
            self.multishot_timer -= 1
            if self.multishot_timer == 0:
                self.powerup_multishot_bonus = 0  # Remove power-up bonus, keep base level
        
        # Update mosquitos
        for mosquito in self.mosquitos[:]:
            mosquito.update(self.player.x, self.player.y)
            if mosquito.is_dead():
                self.mosquitos.remove(mosquito)
                self.score += mosquito.score_value
                self.add_experience(mosquito.exp_value)  # Give EXP for killing mosquitos
        
        # Update power-ups
        for powerup in self.powerups[:]:
            powerup.update()
        
        # Update fire blasts
        for fire_blast in self.fire_blasts[:]:
            fire_blast.update()
            if fire_blast.is_off_screen():
                self.fire_blasts.remove(fire_blast)
        
        # Check collisions between fire blasts and mosquitos
        for fire_blast in self.fire_blasts[:]:
            for mosquito in self.mosquitos:
                if fire_blast.rect.colliderect(mosquito.rect) and not mosquito.on_fire:
                    # Deal damage to mosquito
                    if mosquito.take_damage():
                        # Mosquito died from this hit
                        pass  # mosquito.take_damage() already set it on fire
                    
                    fire_blast.hits_remaining -= 1
                    
                    # Create explosion effect if explosive rounds
                    if fire_blast.explosive:
                        # Damage nearby mosquitos
                        for nearby_mosquito in self.mosquitos:
                            distance = math.sqrt((nearby_mosquito.x - mosquito.x)**2 + (nearby_mosquito.y - mosquito.y)**2)
                            if distance < 50 and not nearby_mosquito.on_fire:  # 50 pixel explosion radius
                                nearby_mosquito.take_damage()
                    
                    # Remove bullet if not piercing or out of hits
                    if not fire_blast.piercing or fire_blast.hits_remaining <= 0:
                        if fire_blast in self.fire_blasts:
                            self.fire_blasts.remove(fire_blast)
                        break
        
        # Check collision between player and power-ups
        for powerup in self.powerups[:]:
            if self.player.rect.colliderect(powerup.rect):
                self.powerups.remove(powerup)
                # Activate multi-shot power-up
                self.powerup_multishot_bonus = min(3, self.powerup_multishot_bonus + 1)  # Max +3 from power-ups
                self.multishot_timer = 600  # 10 seconds at 60 FPS
                self.score += 50  # Bonus points for collecting power-up
                self.add_experience(25)  # Give EXP for collecting power-ups
        
        # Check collision between player and mosquitos (game over condition)
        for mosquito in self.mosquitos:
            if self.player.rect.colliderect(mosquito.rect) and not mosquito.on_fire:
                return False  # Game over
        
        return True
    
    def draw(self):
        self.screen.fill(BLACK)
        
        # Draw game area background
        pygame.draw.rect(self.screen, BLACK, (0, 0, GAME_WIDTH, SCREEN_HEIGHT))
        
        # Draw sidebar background
        pygame.draw.rect(self.screen, (30, 30, 30), (GAME_WIDTH, 0, SIDEBAR_WIDTH, SCREEN_HEIGHT))
        pygame.draw.line(self.screen, WHITE, (GAME_WIDTH, 0), (GAME_WIDTH, SCREEN_HEIGHT), 2)
        
        # Only draw game objects if not showing upgrades
        if not self.showing_upgrades:
            self.player.draw(self.screen)
            
            for mosquito in self.mosquitos:
                mosquito.draw(self.screen)
            
            for powerup in self.powerups:
                powerup.draw(self.screen)
            
            for fire_blast in self.fire_blasts:
                fire_blast.draw(self.screen)
        
        # Draw sidebar UI
        sidebar_x = GAME_WIDTH + 10
        y_offset = 20
        
        # Score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (sidebar_x, y_offset))
        y_offset += 40
        
        # Level (persistent)
        level_text = self.font.render(f"Level: {self.level}", True, YELLOW)
        self.screen.blit(level_text, (sidebar_x, y_offset))
        y_offset += 30
        
        # Runs completed
        runs_text = self.small_font.render(f"Runs: {self.runs_completed}", True, WHITE)
        self.screen.blit(runs_text, (sidebar_x, y_offset))
        y_offset += 25
        
        # Experience bar
        exp_bar_width = SIDEBAR_WIDTH - 30
        exp_bar_height = 15
        exp_bar_x = sidebar_x
        exp_bar_y = y_offset
        
        # Background of exp bar
        pygame.draw.rect(self.screen, GRAY, (exp_bar_x, exp_bar_y, exp_bar_width, exp_bar_height))
        
        # Filled portion of exp bar
        exp_progress = self.experience / self.exp_to_next_level
        filled_width = int(exp_bar_width * exp_progress)
        pygame.draw.rect(self.screen, GREEN, (exp_bar_x, exp_bar_y, filled_width, exp_bar_height))
        
        # Exp bar border
        pygame.draw.rect(self.screen, WHITE, (exp_bar_x, exp_bar_y, exp_bar_width, exp_bar_height), 2)
        y_offset += 25
        
        # Exp text
        exp_text = self.small_font.render(f"EXP: {self.experience}/{self.exp_to_next_level}", True, WHITE)
        self.screen.blit(exp_text, (exp_bar_x, y_offset))
        y_offset += 40
        
        # Multishot indicator (always show for debugging)
        multishot_text = self.small_font.render(f"Bullets: {self.multishot_level}x", True, CYAN)
        self.screen.blit(multishot_text, (sidebar_x, y_offset))
        y_offset += 20
        
        # Debug info
        debug_base = self.small_font.render(f"Base: {self.base_multishot_level}", True, WHITE)
        self.screen.blit(debug_base, (sidebar_x, y_offset))
        y_offset += 15
        
        debug_bonus = self.small_font.render(f"Bonus: {self.powerup_multishot_bonus}", True, WHITE)
        self.screen.blit(debug_bonus, (sidebar_x, y_offset))
        y_offset += 15
        
        if self.multishot_timer > 0:
            timer_text = self.small_font.render(f"Time: {self.multishot_timer//60 + 1}s", True, CYAN)
            self.screen.blit(timer_text, (sidebar_x, y_offset))
        y_offset += 30
        
        # Auto-shoot indicator
        shoot_text = self.small_font.render(f"Auto-shoot: ON", True, GREEN)
        self.screen.blit(shoot_text, (sidebar_x, y_offset))
        y_offset += 20
        
        delay_text = self.small_font.render(f"Rate: {60//self.auto_shoot_delay:.1f}/sec", True, GREEN)
        self.screen.blit(delay_text, (sidebar_x, y_offset))
        y_offset += 40
        
        # Mosquito spawn rate indicator
        if self.current_zombie_spawn_delay > 0:
            mosquito_rate = 60 / self.current_zombie_spawn_delay
            if mosquito_rate > 999:  # Cap display at 999 for readability
                mosquito_text = self.small_font.render(f"Mosquito spawn: 999+/sec", True, RED)
            else:
                mosquito_text = self.small_font.render(f"Mosquito spawn: {mosquito_rate:.1f}/sec", True, RED)
        else:
            mosquito_text = self.small_font.render(f"Mosquito spawn: MAX/sec", True, RED)
        self.screen.blit(mosquito_text, (sidebar_x, y_offset))
        y_offset += 40
        
        # Instructions
        inst_text = self.small_font.render("Arrow keys to move", True, WHITE)
        self.screen.blit(inst_text, (sidebar_x, SCREEN_HEIGHT - 60))
        
        inst_text2 = self.small_font.render("Auto-shooting enabled", True, WHITE)
        self.screen.blit(inst_text2, (sidebar_x, SCREEN_HEIGHT - 40))
        
        # Draw upgrade menu if showing
        if self.showing_upgrades:
            self.draw_upgrade_menu()
        
        pygame.display.flip()
    
    def draw_upgrade_menu(self):
        """Draw the upgrade selection menu"""
        # Semi-transparent overlay
        overlay = pygame.Surface((GAME_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Menu background
        menu_width = 600
        menu_height = 400
        menu_x = (GAME_WIDTH - menu_width) // 2
        menu_y = (SCREEN_HEIGHT - menu_height) // 2
        
        pygame.draw.rect(self.screen, (50, 50, 50), (menu_x, menu_y, menu_width, menu_height))
        pygame.draw.rect(self.screen, WHITE, (menu_x, menu_y, menu_width, menu_height), 3)
        
        # Title
        title_text = self.font.render("LEVEL UP! Choose an Upgrade:", True, YELLOW)
        title_rect = title_text.get_rect(center=(menu_x + menu_width//2, menu_y + 50))
        self.screen.blit(title_text, title_rect)
        
        # Upgrade options
        y_start = menu_y + 100
        for i, (name, description) in enumerate(self.upgrade_options):
            y = y_start + i * 80
            
            # Option number and name
            option_text = self.font.render(f"{i+1}. {name}", True, WHITE)
            self.screen.blit(option_text, (menu_x + 30, y))
            
            # Description
            desc_text = self.small_font.render(description, True, GRAY)
            self.screen.blit(desc_text, (menu_x + 50, y + 30))
        
        # Instructions
        inst_text = self.small_font.render("Press 1, 2, or 3 to select an upgrade", True, CYAN)
        inst_rect = inst_text.get_rect(center=(menu_x + menu_width//2, menu_y + menu_height - 30))
        self.screen.blit(inst_text, inst_rect)
    
    def draw_title_screen(self):
        """Draw the title screen"""
        self.screen.fill(BLACK)
        
        # Create a gradient-like effect with rectangles
        for i in range(10):
            alpha = 20 - i * 2
            color = (0, 100 + i * 15, 0)
            pygame.draw.rect(self.screen, color, (0, i * 90, SCREEN_WIDTH, 90))
        
        # Draw decorative lily pads
        lily_positions = [(200, 600), (400, 700), (900, 650), (1100, 750)]
        for lily_x, lily_y in lily_positions:
            pygame.draw.circle(self.screen, DARK_GREEN, (lily_x, lily_y), 40)
            pygame.draw.circle(self.screen, GREEN, (lily_x, lily_y), 35)
            # Add a small notch to make it look like a lily pad
            pygame.draw.circle(self.screen, BLACK, (lily_x + 25, lily_y - 10), 8)
        
        # Draw decorative mosquitoes flying around
        mosquito_positions = [(300, 200), (800, 150), (1000, 250), (500, 300)]
        for mosq_x, mosq_y in mosquito_positions:
            # Simple mosquito silhouette
            pygame.draw.circle(self.screen, (80, 80, 80), (mosq_x, mosq_y), 5)
            pygame.draw.line(self.screen, (60, 60, 60), (mosq_x - 8, mosq_y), (mosq_x - 3, mosq_y), 1)
        
        # Draw a big decorative frog in the center
        frog_x, frog_y = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50
        # Frog body
        pygame.draw.circle(self.screen, GREEN, (frog_x, frog_y), 60)
        pygame.draw.circle(self.screen, DARK_GREEN, (frog_x, frog_y), 60, 5)
        # Frog eyes
        pygame.draw.circle(self.screen, WHITE, (frog_x - 20, frog_y - 20), 15)
        pygame.draw.circle(self.screen, WHITE, (frog_x + 20, frog_y - 20), 15)
        pygame.draw.circle(self.screen, BLACK, (frog_x - 20, frog_y - 20), 8)
        pygame.draw.circle(self.screen, BLACK, (frog_x + 20, frog_y - 20), 8)
        # Frog mouth
        pygame.draw.arc(self.screen, BLACK, (frog_x - 15, frog_y, 30, 20), 3.14, 6.28, 3)
        
        # Draw fire blast near frog for effect
        fire_x, fire_y = frog_x + 80, frog_y
        pygame.draw.circle(self.screen, ORANGE, (fire_x, fire_y), 10)
        pygame.draw.circle(self.screen, RED, (fire_x, fire_y), 5)
        
        # Title font - create larger font for title
        title_font = pygame.font.Font(None, 96)
        subtitle_font = pygame.font.Font(None, 48)
        
        # Main title
        title_text = title_font.render("FROG vs MOSQUITOS", True, GREEN)
        title_shadow = title_font.render("FROG vs MOSQUITOS", True, DARK_GREEN)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 120))
        shadow_rect = title_shadow.get_rect(center=(SCREEN_WIDTH // 2 + 3, 123))
        
        self.screen.blit(title_shadow, shadow_rect)
        self.screen.blit(title_text, title_rect)
        
        # Subtitle
        subtitle_text = subtitle_font.render("Survive the Swarm!", True, YELLOW)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Instructions
        y_start = SCREEN_HEIGHT // 2 + 100
        instructions = [
            "Use ARROW KEYS to move your frog",
            "Auto-shoot fire blasts at mosquitoes",
            "Collect power-ups to get stronger",
            "Level up to unlock permanent upgrades",
            "Survive as long as you can!"
        ]
        
        for i, instruction in enumerate(instructions):
            inst_text = self.small_font.render(instruction, True, WHITE)
            inst_rect = inst_text.get_rect(center=(SCREEN_WIDTH // 2, y_start + i * 30))
            self.screen.blit(inst_text, inst_rect)
        
        # Pulsing "Press SPACE to Start" text
        pulse = abs(math.sin(pygame.time.get_ticks() / 500))
        start_alpha = int(155 + pulse * 100)
        start_color = (start_alpha, start_alpha, 0)
        
        start_text = subtitle_font.render("Press SPACE to Start", True, start_color)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100))
        self.screen.blit(start_text, start_rect)
        
        pygame.display.flip()
    
    def run(self):
        running = True
        game_active = True
        
        while running:
            running, game_active = self.handle_events(game_active)
            
            if self.game_state == 'title':
                # Show title screen
                self.draw_title_screen()
            elif game_active:
                game_active = self.update()
                self.draw()
            else:
                # Game over screen
                self.screen.fill(BLACK)
                
                # Draw game area background
                pygame.draw.rect(self.screen, BLACK, (0, 0, GAME_WIDTH, SCREEN_HEIGHT))
                
                # Draw sidebar background
                pygame.draw.rect(self.screen, (30, 30, 30), (GAME_WIDTH, 0, SIDEBAR_WIDTH, SCREEN_HEIGHT))
                pygame.draw.line(self.screen, WHITE, (GAME_WIDTH, 0), (GAME_WIDTH, SCREEN_HEIGHT), 2)
                
                # Game over text in center of game area
                game_over_text = self.font.render("GAME OVER!", True, RED)
                final_score_text = self.font.render(f"Final Score: {self.score}", True, WHITE)
                level_text = self.font.render(f"Reached Level: {self.level}", True, YELLOW)
                restart_text = self.font.render("Press SPACEBAR to restart", True, GREEN)
                exit_text = self.small_font.render("Close window to exit", True, GRAY)
                
                # Center everything in the game area
                center_x = GAME_WIDTH // 2
                center_y = SCREEN_HEIGHT // 2
                
                game_over_rect = game_over_text.get_rect(center=(center_x, center_y - 80))
                final_score_rect = final_score_text.get_rect(center=(center_x, center_y - 40))
                level_rect = level_text.get_rect(center=(center_x, center_y - 10))
                restart_rect = restart_text.get_rect(center=(center_x, center_y + 30))
                exit_rect = exit_text.get_rect(center=(center_x, center_y + 70))
                
                self.screen.blit(game_over_text, game_over_rect)
                self.screen.blit(final_score_text, final_score_rect)
                self.screen.blit(level_text, level_rect)
                self.screen.blit(restart_text, restart_rect)
                self.screen.blit(exit_text, exit_rect)
                
                # Show final stats in sidebar
                sidebar_x = GAME_WIDTH + 10
                y_offset = 50
                
                stats_title = self.font.render("Character Stats:", True, WHITE)
                self.screen.blit(stats_title, (sidebar_x, y_offset))
                y_offset += 50
                
                # Persistent character info
                level_stat = self.small_font.render(f"Character Level: {self.level}", True, YELLOW)
                self.screen.blit(level_stat, (sidebar_x, y_offset))
                y_offset += 25
                
                runs_stat = self.small_font.render(f"Runs Completed: {self.runs_completed}", True, WHITE)
                self.screen.blit(runs_stat, (sidebar_x, y_offset))
                y_offset += 25
                
                total_exp_stat = self.small_font.render(f"Total EXP: {self.total_experience}", True, GREEN)
                self.screen.blit(total_exp_stat, (sidebar_x, y_offset))
                y_offset += 40
                
                # This run stats
                run_title = self.font.render("This Run:", True, WHITE)
                self.screen.blit(run_title, (sidebar_x, y_offset))
                y_offset += 35
                
                score_stat = self.small_font.render(f"Score: {self.score}", True, WHITE)
                self.screen.blit(score_stat, (sidebar_x, y_offset))
                y_offset += 25
                
                mosquitos_killed = self.score // 10  # 10 points per mosquito
                mosquito_stat = self.small_font.render(f"Mosquitos killed: {mosquitos_killed}", True, RED)
                self.screen.blit(mosquito_stat, (sidebar_x, y_offset))
                y_offset += 40
                
                # Permanent upgrades summary
                if self.permanent_multishot > 1 or any(self.permanent_upgrades.values()):
                    upgrades_title = self.small_font.render("Permanent Upgrades:", True, CYAN)
                    self.screen.blit(upgrades_title, (sidebar_x, y_offset))
                    y_offset += 25
                    
                    if self.permanent_multishot > 1:
                        bullets_upgrade = self.small_font.render(f"• {self.permanent_multishot} bullets", True, CYAN)
                        self.screen.blit(bullets_upgrade, (sidebar_x, y_offset))
                        y_offset += 20
                
                pygame.display.flip()
            
            self.clock.tick(FPS)
        
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()
