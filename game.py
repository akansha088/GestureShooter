import pygame
import cv2
import mediapipe as mp
import sys
import random
bullets = []
enemies = []
explosions = []
score = 0
lives = 3

pygame.init()
WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gesture Shooter")

player_img = pygame.image.load("assets/playerShip1_blue.png").convert_alpha()
meteor_brown = pygame.image.load("assets/meteorBrown_big3.png").convert_alpha()
meteor_grey = pygame.image.load("assets/meteorGrey_big1.png").convert_alpha()
bullet_img = pygame.image.load("assets/laserBlue01.png").convert_alpha()
explosion_img = pygame.image.load("assets/explosion07.png").convert_alpha()
background = pygame.image.load("assets/purple.png").convert()

player_img = pygame.transform.scale(player_img, (80, 80))
meteor_brown = pygame.transform.scale(meteor_brown, (60, 60))
meteor_grey = pygame.transform.scale(meteor_grey, (60, 60))
bullet_img = pygame.transform.scale(bullet_img, (15, 40))
explosion_img = pygame.transform.scale(explosion_img, (70, 70))
background = pygame.transform.scale(background, (WIDTH, HEIGHT))


clock = pygame.time.Clock()

player = pygame.Rect(350, 500, 80, 80)



cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

last_shot = 0

ENEMY_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(ENEMY_EVENT, 1000)
game_over = False

running = True

while running:
   
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            cap.release()
            pygame.quit()
            sys.exit()


        elif event.type == ENEMY_EVENT:

            size = random.choice([40, 60, 80])

            enemy = {
              "rect": pygame.Rect(
                 random.randint(0, WIDTH - size),
                 0,
                 size,
                 size
               ),
               "image": pygame.transform.scale(
                  random.choice([meteor_brown, meteor_grey]),
                  (size, size)
                )
            }

            enemies.append(enemy)

    success, frame = cap.read()

    if success:

        frame = cv2.flip(frame,1)

        rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

        results = hands.process(rgb)

        if results.multi_hand_landmarks:

            hand = results.multi_hand_landmarks[0]

            x = int(hand.landmark[8].x * WIDTH)

            player.centerx = max(
            player.width // 2,
            min(x, WIDTH - player.width // 2)
        )

            tip = hand.landmark[8]
            pip = hand.landmark[6]

            # Shoot when index finger is up
            if tip.y < pip.y:

                current = pygame.time.get_ticks()

                if current-last_shot > 300:
                    bullets.append(
                        pygame.Rect(
                            player.centerx-7,
                            player.top + 5,
                            15,
                            40
                        )
                    )

                    last_shot = current
    

    # Move bullets
    for bullet in bullets[:]:

        bullet.y -= 10

        if bullet.bottom < 0:
            bullets.remove(bullet)

    # move enemies
    for enemy in enemies[:]:

        enemy["rect"].y += 4

        if enemy["rect"].top > HEIGHT:
           enemies.remove(enemy)
           lives -= 1
           if lives <= 0:
              game_over = True

# Collision Detection
    for bullet in bullets[:]:
        for enemy in enemies[:]:
     
            if bullet.colliderect(enemy["rect"]):
               explosions.append({
                  "rect": enemy["rect"].copy(),
                  "time": pygame.time.get_ticks()
               })

               if bullet in bullets:
                  bullets.remove(bullet)

               if enemy in enemies:
                  enemies.remove(enemy)

               score += 10

               break
#============================
#draw everything
#=========================
    #draw background
    screen.blit(background, (0, 0))

    #draw player
    screen.blit(player_img, player)

    # Draw bullets
    for bullet in bullets:
        screen.blit(bullet_img, bullet)

    # Draw meteor
    for enemy in enemies:
        screen.blit(enemy["image"], enemy["rect"])

    # Draw explosions
    current_time = pygame.time.get_ticks()

    for explosion in explosions[:]:
        screen.blit(explosion_img, explosion["rect"])

        if current_time - explosion["time"] > 200:  # 200 milliseconds
           explosions.remove(explosion)

    #draw score 
    font = pygame.font.SysFont(None,40)

    score_text = font.render(
    f"Score : {score}",
    True,
    (255,255,255)
    )
    screen.blit(score_text, (20, 20))

    #Draw lives
    lives_text = font.render(
    f"Lives : {lives}",
    True,
    (255, 255, 255)
    )

    screen.blit(lives_text, (20, 60))

    if game_over:

       screen.blit(background, (0, 0))

       game = pygame.font.SysFont(None, 80).render(
           "GAME OVER", True, (255, 0, 0)
       )

       score_text = pygame.font.SysFont(None, 50).render(
           f"Score : {score}", True, (255,255,255)
       )

       restart = pygame.font.SysFont(None,40).render(
           "Press R to Restart", True, (255,255,255)
       )

       screen.blit(game, (190,180))
       screen.blit(score_text,(280,280))
       screen.blit(restart,(240,350))

       pygame.display.update()

       # Wait for restart
       waiting = True

       while waiting:

          for event in pygame.event.get():

              if event.type == pygame.QUIT:
                  cap.release()
                  pygame.quit()
                  sys.exit()

              if event.type == pygame.KEYDOWN:

                 if event.key == pygame.K_r:
                     pygame.time.set_timer(ENEMY_EVENT, 1000)

                     score = 0
                     lives = 3

                     bullets.clear()
                     enemies.clear()
                     explosions.clear()

                     player.x = 350
                     player.y = 500
                     last_shot = 0

                     game_over = False
                     waiting = False

                 elif event.key == pygame.K_q:

                     cap.release()
                     pygame.quit()
                     sys.exit()

       continue
    pygame.display.update()
    clock.tick(60)