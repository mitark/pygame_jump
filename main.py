import pygame

class Robot:
    image = pygame.image.load("robo.png")
    jump_speed = 4

    def __init__(self, window_height):
        self.x = 30
        self.y_on_the_floor = window_height - Robot.image.get_height()
        self.y = self.y_on_the_floor

    def jump(self):
        # Generator that yields y-coordinates for the duration of the jump
        y = self.y
        arc = Game.height - Robot.image.get_height() - Box.width - 80
        
        # Going up
        while y > arc:
            y -= Robot.jump_speed
            yield y

        # Going down        
        while y < self.y_on_the_floor:
            y += Robot.jump_speed
            yield y


class Box:
    speed = -4
    width = 60

    def __init__(self):
        self.x = Game.width + Box.width
        self.y = Game.height - Box.width
        self.rect = pygame.Rect(self.x, self.y, Box.width, Box.width)

    def draw(self, window):
        return pygame.draw.rect(window, (191, 76, 48), self.rect)
    
    def move(self):
        # Move box to the left except when box is outside of screen return it to the right 
        if self.x > - Box.width:
            self.rect.move_ip(Box.speed, 0)
            self.x += Box.speed
        else:
            self.rect.move_ip(Game.width + Box.width, 0)
            self.x += Game.width + Box.width

class Game:
    width = 560
    height = 420

    def __init__(self):
        pygame.init()
        
        self.window = pygame.display.set_mode((Game.width, Game.height))
        self.font = pygame.font.SysFont("Trebuchet MS", 24)
        self.clock = pygame.time.Clock()
        self.y_generator = ""
        self.score = 0
        self.speed_up_counter = 1
        self.game_is_over = False
        self.new_game = False

    def run(self):
        self.instruction_screen()
        # Listen for events for the duration of the game
        self.event_listener()
        self.game_over_screen()

        # game_over_screen sets new_game = True if player starts new game
        if self.new_game == True:
            self.reset_game()
            self.run()
    
    def instruction_screen(self):
        self.print_instruction_text()
        
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return
    
    def event_listener(self):
        robot = Robot(Game.height) # Robot constructor needs the window height, so that robot is generated on the floor
        box = Box()
        jumping = False

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
                
                if event.type == pygame.KEYDOWN and jumping == False:
                    if event.key == pygame.K_SPACE:
                        jumping = True
                        # y_generator yields y-coords for the duration of the jump
                        self.y_generator = robot.jump() 

            if self.game_is_over == False:
                if jumping:
                    try:
                        robot.y = next(self.y_generator)
                    except:
                        jumping = False
                self.update_score(box, robot)
                self.create_frame(box, robot)

                self.clock.tick(60)
            else:
                return

    def update_score(self, box, robot):
        # Check if box hit robot
        if box.x + 5 <= robot.x <= box.x + Box.width - 5 and robot.y + 5 <= box.y <= robot.y + Robot.image.get_height() - 5:
            self.game_is_over = True
        # When box reaches the left side of screen, add point to score
        elif box.x <= - Box.width:
            self.score += 1
            if self.score % 5 == 0:
                self.speed_up()

    def create_frame(self, box, robot):
        self.window.fill((0, 0, 0))
        self.window.blit(Robot.image, (robot.x, robot.y))
        self.print_score_text()  

        box.move()
        box.draw(self.window)          
        
        pygame.display.flip()
    
    def speed_up(self):
        Box.speed -= 1
        Robot.jump_speed += 1
        self.speed_up_counter += 1
    
    def game_over_screen(self):
        self.print_game_over_text()
        
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.new_game = True
                        return

    def reset_game(self):
        self.score = 0
        self.game_is_over = False
        
        Box.speed = -4
        Robot.jump_speed = 4
        self.speed_up_counter = 1

        self.new_game = False

    def print_instruction_text(self):
        instruction_text = self.font.render("Jump over boxes by pressing Space", True, (215, 217, 104))
        start_text = self.font.render("Press Space to Start", True, (215, 217, 104))

        self.window.fill((0, 0, 0))
        self.window.blit(instruction_text, (Game.width / 2 - instruction_text.get_width() / 2, Game.height / 3  - instruction_text.get_height() + 20))
        self.window.blit(start_text, (Game.width / 2 - start_text.get_width() / 2, 2 * Game.height / 3 - start_text.get_height() - 20))

        pygame.display.flip()

    def print_score_text(self):
        pisteteksti = self.font.render(f"Speed: {self.speed_up_counter * 'I':10} Score: {self.score}",True, (215, 217, 104))
        self.window.blit(pisteteksti, (Game.width - pisteteksti.get_width() - 30, pisteteksti.get_height()))

    def print_game_over_text(self):
        self.window.fill((0, 0, 0))
        game_over_text = self.font.render("Game Over", True, (215, 217, 104))
        your_score_text = self.font.render(f"Your score was {self.score}", True, (215, 217, 104))
        new_game_text = self.font.render(f"Press Space to play again", True, (215, 217, 104))

        self.window.blit(game_over_text, (Game.width / 2 - game_over_text.get_width() / 2, Game.height / 4 - game_over_text.get_height() + 20))
        self.window.blit(your_score_text, (Game.width / 2 - your_score_text.get_width() / 2,  Game.height / 2 - your_score_text.get_height()))
        self.window.blit(new_game_text, (Game.width / 2 - new_game_text.get_width() / 2, 3 * Game.height / 4 - new_game_text.get_height() - 20))

        pygame.display.flip()

if __name__ == "__main__":
    game = Game()
    game.run()