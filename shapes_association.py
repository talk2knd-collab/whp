import pygame
pygame.init()

WIDTH=600
HEIGHT=600

screen=pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Shapes")


screen.fill("Blue")




while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                pygame.draw.circle(screen, "white",(300,420),100)
            if event.key == pygame.K_l:
                pygame.draw.line(screen, "orange",(100,75),(240,160),4)
            if event.key == pygame.K_p:
                pygame.draw.polygon(screen,"darkred",[(180, 220),(400, 70),(620, 220)])
            if event.key == pygame.K_r:
                pygame.draw.rect(screen,"green",(50,70,80,50))

    pygame.display.update()








   


    pygame.display.update()