import pygame, math, sys, random
from button import Button

pygame.init()

clock = pygame.time.Clock()

#window size
screen = pygame.display.set_mode((1280, 690))

#colors
white = (255,255,255)
yellow = (255,255,0)
green = (0,255,0)
red = (255,0,0)
blue = (0,0,255)
black = (0,0,0)
purple = (255,0,255)

#Width and height variables
width = screen.get_width()
height = screen.get_height()

#Game variables
enemySpeed = 2
score = 0
enemiesKilled = 0
#Font
smallFont = pygame.font.SysFont('comicsans', 35)

bg = pygame.image.load("Assets/purpleBG.jpg")

#Square class 
class Square:
    def __init__(self, color, x, y, width, height):
        self.rect = pygame.Rect(x,y,width,height)
        self.color = color
        self.direction = 'E'
        self.speed = 5
    
    #moves the square in one of the 4 carndial directions 
    def move(self):
        if self.direction == 'E':
            self.rect.x = self.rect.x+self.speed
        if self.direction == 'W':
            self.rect.x = self.rect.x-self.speed
        if self.direction == 'N':
            self.rect.y = self.rect.y-self.speed
        if self.direction == 'S':
            self.rect.y = self.rect.y+self.speed

    def collided(self, other_rect):
        #return true if self collided with other rect
        return self.rect.colliderect(other_rect)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)

class HealthBar:
    def __init__(self, x, y, width, height, maxHP):
        self.x = x
        self.y = y
        self.height = height
        self.width = width
        self.hp = maxHP
        self.maxHP = maxHP
    #draws the hp bar
    def draw(self, screen):
        #calculate health ratio
        ratio = self.hp/self.maxHP
        pygame.draw.rect(screen, red, (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, green, (self.x, self.y, self.width * ratio, self.height))


def get_font(size): # Returns comic sans in the desired size
    return pygame.font.SysFont('comicsans', size)

#create player, bullets, and enemies
        #Build a square
player = Square(purple, 640, 345, 20, 20)
bullets = []
enemies = []

#create health bar
healthBar = HealthBar(100, 50, 300, 40, 100)

def play():
    while True:
        #assigns global to variables
        global score
        global enemySpeed
        global enemiesKilled
        
        #gets position of the mouse in the game screen
        PLAY_MOUSE_POS = pygame.mouse.get_pos()

        screen.fill("black")

        #creates back button to main menu
        PLAY_BACK = Button(image=None, pos=(1200, 50), 
                            text_input="BACK", font=get_font(35), base_color="White", hovering_color="Green")
        PLAY_BACK.changeColor(PLAY_MOUSE_POS)
        PLAY_BACK.update(screen)

        #Get user input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            #if back button is pressed, reloads the main menu
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BACK.checkForInput(PLAY_MOUSE_POS):
                    resetGame()
                    enemiesKilled = 0
                    score = 0 
                    enemySpeed = 2
                    main_menu()
            elif event.type == pygame.KEYDOWN:
                print(event.key)
                if event.key == 119: #W key is pressed
                    player.direction = 'N'
                if event.key == 97: #A key is pressed
                    player.direction = 'W'                    
                if event.key == 115: #S key is pressed
                    player.direction = 'S'
                if event.key == 100: #D key is pressed
                    player.direction = 'E'
                if event.key == 32: #Space is pressed
                    #fires bullet
                    spawnX = (player.rect.x + player.rect.width/2-5)
                    spawnY = (player.rect.y + player.rect.height/2-5)
                    bullet = Square(red, spawnX, spawnY, 10, 10)
                    bullet.direction = player.direction
                    bullet.speed = 10
                    bullets.append(bullet)
        #Update
        for bullet in bullets:
            bullet.move()
        for enemy in enemies:
            enemy.move()
        player.move()
        #spawns enemies and the top of the screen and have them move down 
        if random.randint(1, 40) == 15: 
            x = random.randint(40,screen.get_width()-40)
            enemy = Square(blue, x,-40, 40, 40)
            enemy.speed = enemySpeed
            enemy.direction = 'S'
            enemies.append(enemy)

        #check for collisions
        #If bullet collides with enemy
        for i in reversed(range(len(bullets))):
            for j in reversed(range(len(enemies))):
                if bullets[i].collided(enemies[j].rect):
                    del enemies[j]
                    del bullets[i]
                    score += 1
                    enemiesKilled += 1
                    if enemiesKilled % 5 == 0:
                        enemySpeed += 1
                    break
        #If player collides with enemy
        for i in reversed(range(len(enemies))):
            if enemies[i].collided(player.rect):
                del enemies[i]
                healthBar.hp -= 20
                if healthBar.hp <= 0:
                    resetGame()
                    enemiesKilled = 0
                    score = 0 
                    enemySpeed = 2
                    main_menu()
                break
        #Score display
        scoreText = get_font(35).render("Score: " + str(score), True, white)
        screen.blit(scoreText, (500, 50))

        #Drawing goes 
        for bullet in bullets:
            bullet.draw(screen)
        for enemy in enemies:
            enemy.draw(screen)
        player.draw(screen)
        healthBar.draw(screen)
        pygame.display.update()
        clock.tick(30) #30 FPS

def main_menu():
    while True:
        screen.blit(bg,(0,0))

        #gets the position of the mouse in the main menu
        MENU_MOUSE_POS = pygame.mouse.get_pos()

        #displays the "MAIN MENU" text and gets the rect of the text
        MENU_TEXT = get_font(100).render("MAIN MENU", True, "#dd0101")
        MENU_RECT = MENU_TEXT.get_rect(center=(640, 100))

        #creates the play and quit buttons using the button class
        PLAY_BUTTON = Button(image=pygame.image.load("assets/Play Rect.png"), pos=(640, 350), 
                            text_input="PLAY", font=get_font(75), base_color="#2bff00cc", hovering_color="White")
        QUIT_BUTTON = Button(image=pygame.image.load("assets/Quit Rect.png"), pos=(640, 550), 
                            text_input="QUIT", font=get_font(75), base_color="#14054d", hovering_color="White")
        
        screen.blit(MENU_TEXT, MENU_RECT)
        #for each button given, it runs the change color function if the mouse is hovered over,
        #and updates the screen
        for button in [PLAY_BUTTON, QUIT_BUTTON]:
            button.changeColor(MENU_MOUSE_POS)
            button.update(screen)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                #runs the play funciton when the play button is pressed
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                    play()
                #quits the game if the quit button is pressed
                if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                    pygame.quit()
                    sys.exit()

        pygame.display.update()

def resetGame():
    player.rect.x = 640
    player.rect.y = 345
    bullets.clear()
    enemies.clear()
    healthBar.hp = healthBar.maxHP



main_menu()