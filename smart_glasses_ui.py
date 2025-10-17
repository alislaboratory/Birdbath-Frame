import pygame
import sys
from datetime import datetime
import math

# Initialize Pygame
pygame.init()

# Display settings
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
FPS = 30

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
BLUE = (100, 150, 255)

# Fonts
try:
    FONT_LARGE = pygame.font.Font(None, 72)
    FONT_MEDIUM = pygame.font.Font(None, 48)
    FONT_SMALL = pygame.font.Font(None, 32)
except:
    FONT_LARGE = pygame.font.SysFont('arial', 72)
    FONT_MEDIUM = pygame.font.SysFont('arial', 48)
    FONT_SMALL = pygame.font.SysFont('arial', 32)


class SmartGlassesUI:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Smart Glasses Display")
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Weather data (mock - you can replace with API call)
        self.weather_temp = 72
        self.weather_condition = "Sunny"
        self.weather_icon = "☀"
        
    def draw_clock(self):
        """Draw digital clock in top-right corner"""
        now = datetime.now()
        time_str = now.strftime("%H:%M")
        date_str = now.strftime("%a, %b %d")
        
        # Render time
        time_surface = FONT_LARGE.render(time_str, True, CYAN)
        time_rect = time_surface.get_rect()
        time_rect.topright = (SCREEN_WIDTH - 20, 20)
        self.screen.blit(time_surface, time_rect)
        
        # Render date
        date_surface = FONT_SMALL.render(date_str, True, WHITE)
        date_rect = date_surface.get_rect()
        date_rect.topright = (SCREEN_WIDTH - 20, time_rect.bottom + 5)
        self.screen.blit(date_surface, date_rect)
    
    def draw_weather(self):
        """Draw weather info in top-left corner"""
        # Temperature
        temp_str = f"{self.weather_temp}°F"
        temp_surface = FONT_MEDIUM.render(temp_str, True, ORANGE)
        temp_rect = temp_surface.get_rect()
        temp_rect.topleft = (20, 20)
        self.screen.blit(temp_surface, temp_rect)
        
        # Condition
        condition_surface = FONT_SMALL.render(self.weather_condition, True, WHITE)
        condition_rect = condition_surface.get_rect()
        condition_rect.topleft = (20, temp_rect.bottom + 5)
        self.screen.blit(condition_surface, condition_rect)
        
        # Weather icon/emoji
        try:
            icon_surface = FONT_LARGE.render(self.weather_icon, True, YELLOW)
            icon_rect = icon_surface.get_rect()
            icon_rect.topleft = (20, condition_rect.bottom + 10)
            self.screen.blit(icon_surface, icon_rect)
        except:
            pass
    
    def draw_graphic(self):
        """Draw a simple animated graphic in the center"""
        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2 + 50
        
        # Animated pulsing circle
        time_ms = pygame.time.get_ticks()
        pulse = math.sin(time_ms / 500) * 10
        radius = int(40 + pulse)
        
        # Outer circles for effect
        pygame.draw.circle(self.screen, (0, 100, 200), (center_x, center_y), radius + 20, 2)
        pygame.draw.circle(self.screen, (0, 150, 255), (center_x, center_y), radius + 10, 2)
        pygame.draw.circle(self.screen, CYAN, (center_x, center_y), radius, 0)
        
        # Inner glow
        pygame.draw.circle(self.screen, WHITE, (center_x, center_y), radius // 2, 0)
        
        # Draw some orbiting dots
        for i in range(3):
            angle = (time_ms / 1000 + i * 2.094) % (2 * math.pi)
            orbit_radius = 80
            dot_x = center_x + int(math.cos(angle) * orbit_radius)
            dot_y = center_y + int(math.sin(angle) * orbit_radius)
            pygame.draw.circle(self.screen, BLUE, (dot_x, dot_y), 6, 0)
    
    def draw_footer(self):
        """Draw a simple status bar at bottom"""
        # Status text
        status_text = "Smart Glasses • Active"
        status_surface = FONT_SMALL.render(status_text, True, (150, 150, 150))
        status_rect = status_surface.get_rect()
        status_rect.midbottom = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 10)
        self.screen.blit(status_surface, status_rect)
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_q:
                    self.running = False
    
    def update(self):
        """Update UI elements (can add animations, data updates here)"""
        pass
    
    def draw(self):
        """Draw all UI elements"""
        # Clear screen with black background
        self.screen.fill(BLACK)
        
        # Draw all components
        self.draw_clock()
        self.draw_weather()
        self.draw_graphic()
        self.draw_footer()
        
        # Update display
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        print("Smart Glasses UI Started")
        print(f"Display: {SCREEN_WIDTH}x{SCREEN_HEIGHT}")
        print("Press ESC or Q to quit")
        
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


def main():
    ui = SmartGlassesUI()
    ui.run()


if __name__ == "__main__":
    main()

