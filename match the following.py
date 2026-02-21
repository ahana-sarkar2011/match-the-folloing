import pygame
pygame.init()

WIDTH = 600
HEIGHT = 600

score = 0

screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("blue")

ludo = pygame.image.load("lesson 6-match the following/images/ludo.png")
ludoimgrect = pygame.Rect(100,100,80,80)
pygame.draw.rect(screen,"blue",ludoimgrect,3)
screen.blit(ludo,ludoimgrect)

candy = pygame.image.load("lesson 6-match the following/images/candycrush.jpg")
candyimgrect = pygame.Rect(100,200,80,80)
pygame.draw.rect(screen,"blue",candyimgrect,3)
screen.blit(candy,candyimgrect)

subsur = pygame.image.load("lesson 6-match the following/images/subwaysurfer.png")
subsurimgrect = pygame.Rect(100,300,80,80)
pygame.draw.rect(screen,"blue",subsurimgrect,3)
screen.blit(subsur,subsurimgrect)

temple = pygame.image.load("lesson 6-match the following/images/templerun.png")
templeimgrect = pygame.Rect(100,400,80,80)
pygame.draw.rect(screen,"blue",templeimgrect,3)
screen.blit(temple,templeimgrect)

font = pygame.font.SysFont("calisto",40)
candyname = font.render("Candy crush",True,"black")
candynamerect = pygame.Rect(250,130,230,50)
screen.blit(candyname,candynamerect)

templename = font.render("Temple run",True,"black")
templenamerect = pygame.Rect(250,230,230,50)
screen.blit(templename,templenamerect)

ludoname = font.render("Ludo",True,"black")
ludonamerect = pygame.Rect(250,330,230,50)
screen.blit(ludoname,ludonamerect)

subsurname = font.render("Subway Surfers",True,"black")
subsurnamerect = pygame.Rect(250,430,230,50)
screen.blit(subsurname,subsurnamerect)

pygame.display.update()

matches = [(ludoimgrect,ludonamerect),(candyimgrect,candynamerect),(templeimgrect,templenamerect),(subsurimgrect,subsurnamerect)]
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
            pygame.draw.rect(screen,"blue",scoretextrect)
            screen.blit(scoretext,scoretextrect)
    pygame.display.update()