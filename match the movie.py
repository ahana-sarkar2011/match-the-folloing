import pygame
pygame.init()

WIDTH = 400
HEIGHT = 600

score = 0

screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("pink")

moana1 = pygame.image.load("lesson 6-match the following/images/moana1.png")
moana1rect = pygame.Rect(100,100,80,80)
pygame.draw.rect(screen,"pink",moana1rect,3)
screen.blit(moana1,moana1rect)

frozen1 = pygame.image.load("lesson 6-match the following/images/frozen1.png")
frozen1rect = pygame.Rect(100,200,80,80)
pygame.draw.rect(screen,"pink",frozen1rect,3)
screen.blit(frozen1,frozen1rect)

mickey1 = pygame.image.load("lesson 6-match the following/images/mickey1.png")
mickey1rect = pygame.Rect(100,300,80,80)
pygame.draw.rect(screen,"pink",mickey1rect,3)
screen.blit(mickey1,mickey1rect)

toy1 = pygame.image.load("lesson 6-match the following/images/toystory1.png")
toy1rect = pygame.Rect(100,400,80,80)
pygame.draw.rect(screen,"pink",toy1rect,3)
screen.blit(toy1,toy1rect)

font = pygame.font.SysFont("curlz",40)

toy2 = pygame.image.load("lesson 6-match the following/images/toystory2.png")
toy2rect = pygame.Rect(250,130,230,50)
pygame.draw.rect(screen,"pink",toy2rect,3)
screen.blit(toy2,toy2rect)

moana2 = pygame.image.load("lesson 6-match the following/images/moana2.png")
moana2rect = pygame.Rect(250,230,230,50)
pygame.draw.rect(screen,"pink",moana2rect,3)
screen.blit(moana2,moana2rect)

mickey2 = pygame.image.load("lesson 6-match the following/images/mickey2.png")
mickey2rect = pygame.Rect(250,330,230,50)
pygame.draw.rect(screen,"pink",mickey2rect,3)
screen.blit(mickey2,mickey2rect)

frozen2 = pygame.image.load("lesson 6-match the following/images/frozen2.png")
frozen2rect = pygame.Rect(250,430,230,50)
pygame.draw.rect(screen,"pink",frozen2rect,3)
screen.blit(frozen2,frozen2rect)

pygame.display.update()

matches = [(moana1rect,moana2rect),(toy1rect,toy2rect),(mickey1rect,mickey2rect),(frozen1rect,frozen2rect)]
start_pos = None
end_pos = None
start_rect = None
end_rect = None

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            start_pos = pygame.mouse.get_pos()
            clicked_on_valid_area = False
            for img_rect, text_rect in matches:
                if img_rect.collidepoint(start_pos):
                    clicked_on_valid_area = True
                    start_rect = img_rect
                    break
            if clicked_on_valid_area == True:
                pygame.draw.circle(screen,"black",start_pos,3)
        if event.type == pygame.MOUSEBUTTONUP:
            end_pos = pygame.mouse.get_pos()
            released_on_valid_area = False
            for img_rect, text_rect in matches:
                if text_rect.collidepoint(end_pos):
                    released_on_valid_area = True
                    end_rect = text_rect
                    break
            if clicked_on_valid_area == True and released_on_valid_area == True:
                pygame.draw.circle(screen,"black",end_pos,3)
            if clicked_on_valid_area and released_on_valid_area:
                correct = False
                for img_rect,text_rect in matches:
                    if img_rect == start_rect and text_rect == end_rect:
                        correct = True
                        score += 1
                        pygame.draw.line(screen,"green",start_pos,end_pos,3)
                        break
                if correct == False:
                    pygame.draw.line(screen,"red",start_pos,end_pos,3)
                    score -= 1
            scoretext = font.render("score:"+str(score),True,"black")
            scoretextrect = pygame.Rect(10,10,160,50)
            pygame.draw.rect(screen,"pink",scoretextrect)
            screen.blit(scoretext,scoretextrect)
    pygame.display.update()