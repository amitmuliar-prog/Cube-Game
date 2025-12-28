import pygame
from sys import exit
from random import randint


pygame.init()

def ScoreDisplay():
    CurrentTime = (pygame.time.get_ticks()//1000) - StartTime
    ScoreSurf = TestFont.render(f'Score : {CurrentTime}', False , 'White')
    ScoreRect = ScoreSurf.get_rect(topleft = (0 ,0))
    screen.blit(ScoreSurf , ScoreRect)
    return CurrentTime

def ObsticleMovement(EnemyList):
    if EnemyList:
        for EnemyRect in EnemyList :
            EnemyMoveSpeed = 6
            EnemyRect.x -= EnemyMoveSpeed

            if Score%20 == 0 :
                EnemyMoveSpeed*2


            if EnemyRect.bottom == 500 : 
                screen.blit(SpikeSurface , EnemyRect)
            else:
                screen.blit(GhostSurface , EnemyRect)



             

        EnemyList = [Enemy for Enemy in EnemyList if Enemy.x > -50]

        return EnemyList
    else:
        return []

def OnCollide(Player , EnemieList):
    for EnemyRect in EnemieList:
        if Player.colliderect(EnemyRect):
            if (EnemyRect.bottom == 440 and IsPlayerCrouched==False) or (Player.bottom != 500):
                GameOverSound.play()
                return False


        if Player.colliderect(EnemyRect):
            if EnemyRect.bottom == 500:
                return False
                
            elif EnemyRect.bottom == 440 and IsPlayerCrouched and Player.bottom == 500: 
                return True

            return False
         
    return True


screen = pygame.display.set_mode((800 , 600))
pygame.display.set_caption("Test")
clock = pygame.time.Clock()

TestFont = pygame.font.Font('Fonts/VCR_OSD_MONO_1.001.ttf' , 40)


GameActive = False
StartTime = 0
Score = 0

BackgroundSurface = pygame.image.load('Graphics/Background01.jpg').convert()
BackgroundRect = BackgroundSurface.get_rect(topright = (800 , 0))

BackgroundSurface02 = pygame.image.load('Graphics/Background01.jpg')
BackgroundRect02 = BackgroundSurface02.get_rect(topright = (1600,0))

Surface1 = pygame.Surface((800 , 100))
Surface1.fill("#212121")

Surface2 = pygame.Surface((800 , 20))
Surface2.fill("#262626")


PlayerSurfCrouched = pygame.image.load('Graphics/Player/Test.png')
Player_surf = pygame.image.load('Graphics/Player/PlayerSprite.png')
PlayerRec = Player_surf.get_rect(midbottom = (70 , 500))
PlayerGrav = 0
IsPlayerCrouched  = False




GameName = TestFont.render( "Cube Jump" , False , 'Black')
GameNameRect = GameName.get_rect(midbottom = (400,200))


#SkySurface = pygame.image.load('Graphics/sky.png')
#GroundSurface = pygame.image.load('Graphics/Ground.png')

#Game Sounds

StartSoundPlayed = False

JumpSound =  pygame.mixer.Sound("Sound/PlayerJump.wav")
GameStartSound =  pygame.mixer.Sound("Sound/GameStart.wav")
GameOverSound =  pygame.mixer.Sound("Sound/GameOver.wav")



#Enemies

SpikeSurface = pygame.image.load('Graphics/Enemies/Spike/Spike.png').convert_alpha()

GhostSurface = pygame.image.load('Graphics/Enemies/Ghost/Ghost1.png')

EnemyRectList = []

#Game


# Timer Logic
ObsticleTimer = pygame.USEREVENT + 1
pygame.time.set_timer(ObsticleTimer ,1200)

IsActive = True

#Game Loop
while IsActive:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        
        if GameActive :
            
            #Player Controls

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and PlayerRec.bottom >= 500 : 
                    JumpSound.play()
                    PlayerGrav = -20

             # When the player is crouched       

            if event.type == pygame.KEYDOWN :
                if(event.key == pygame.K_LCTRL) and (PlayerRec.bottom == 500) : 
                    Player_surf = PlayerSurfCrouched
                    IsPlayerCrouched  = True
                
            if event.type == pygame.KEYUP :
                if event.key == pygame.K_LCTRL : 
                    Player_surf = pygame.image.load('Graphics/Player/PlayerSprite.png')
                    print("player is not crouched")
                    IsPlayerCrouched  = False


                    

            if event.type == ObsticleTimer and GameActive == True:
                
                if randint(0,2):
                    EnemyRectList.append(SpikeSurface.get_rect(bottomright = (randint(900 , 1200) ,500 )))
                else:
                    EnemyRectList.append(GhostSurface.get_rect(bottomright = (randint(900 , 1200) ,440 )))
            
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                PlayerRec.x = 70
                StartTime = (pygame.time.get_ticks()//1000)
                GameActive = True
                EnemyRectList.clear()
                
    if GameActive:

        screen.blit(BackgroundSurface02 , BackgroundRect02)
        screen.blit(BackgroundSurface ,BackgroundRect)
        screen.blit(Surface2 , (0,490))
        screen.blit(Surface1 ,(0,500))
        #pygame.draw.rect(screen , 'Gray' , ScoreRec,15)
        #pygame.draw.rect(screen , 'Gray' , ScoreRec) 
        #screen.blit(ScoreSurf , ScoreRec)
        Score = ScoreDisplay()

        #Moving Background
        
        BackgroundRect.x -= 1
        BackgroundRect02.x -= 1
        if BackgroundRect.right <= 0 :
            BackgroundRect.topright = (1600 , 0)
        if BackgroundRect02.right <= 0:
            BackgroundRect02.topright = (1600 , 0)




        #Obsticle Loop Function

        EnemyRectList = ObsticleMovement(EnemyRectList)

        #Player
        PlayerGrav += 1
        PlayerRec.y += PlayerGrav
        if PlayerRec.bottom >= 500:
            PlayerRec.bottom = 500
        screen.blit(Player_surf , PlayerRec )

    
    
        #Collision

        GameActive = OnCollide(PlayerRec , EnemyRectList )

    else:
        
        StartText = TestFont.render('Press SPACE To Start' , False , 'Black')
        StartText = pygame.transform.rotozoom(StartText , 0 , 0.6 )
        StartTextRect = StartText.get_rect(midbottom = (400,450))

        ScoreReturn = TestFont.render(f'Your last score : {Score}' , False , 'Black') 
        ScoreReturnRect = ScoreReturn.get_rect(midbottom = (400,380))

        Player_surf = pygame.image.load('Graphics/Player/PlayerSprite.png')

        screen.fill('Gray')
        
        screen.blit( GameName , GameNameRect)

        if Score == 0 :
            screen.blit(StartText , StartTextRect)
        else:
            screen.blit(ScoreReturn , ScoreReturnRect)
        if not StartSoundPlayed:
                GameStartSound.play()
                StartSoundPlayed = True


    pygame.display.update()
    clock.tick(60)