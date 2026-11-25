import pygame
import cv2
import sys

from game.engine import GameEngine
from pose.detector import PoseDetector
from pose.gestures import GestureDetector
from pose.controller import PoseController, MOVE_LEFT, MOVE_RIGHT, JUMP, SLIDE_START, SLIDE_STOP
from utils.camera import ThreadedCamera
from utils.fps import FPSCounter
from config.constants import SCREEN_WIDTH, WINDOW_NAME

from core.state_manager import GameState

def main():
    # Initialize Pygame
    pygame.init()
    
    # Setup Window
    WIDTH, HEIGHT = 800, 700
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(WINDOW_NAME)
    clock = pygame.time.Clock()

    # Initialize Components
    game = GameEngine()
    detector = PoseDetector()
    gesture_detector = GestureDetector()
    pose_controller = PoseController()
    fps_counter = FPSCounter()
    
    current_state = GameState.MENU
    calibration_start_time = 0
    
    # Start Threaded Camera
    try:
        camera = ThreadedCamera(0).start()
    except Exception as e:
        print(f"❌ Error starting camera: {e}")
        return

    print("✅ System Ready - Temple AI Run Started")

    running = True
    while running:
        # 1. Handle CV (Input Phase)
        success, frame = camera.read()
        
        gesture = "IDLE"
        if success:
            frame = cv2.flip(frame, 1)
            results = detector.detect(frame)
            frame = detector.draw(frame, results)
            
            if current_state == GameState.CALIBRATE:
                if time.time() - calibration_start_time > 3: # 3 second wait for T-Pose
                    if gesture_detector.calibrate(results):
                        current_state = GameState.PLAY
                else:
                    cv2.putText(frame, "HOLD STILL...", (200, 200), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)
            
            gesture = gesture_detector.detect(results)
            if current_state == GameState.PLAY:
                pose_controller.update(gesture)
            
            cv2.imshow("CV Feedback", frame)

        # 2. Handle Events (Pygame)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if current_state == GameState.MENU:
                if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
                    current_state = GameState.CALIBRATE
                    calibration_start_time = time.time()
                    gesture_detector.reset_calibration()

            elif current_state == GameState.PLAY:
                # Pose Controller Events
                if event.type == MOVE_LEFT: game.player.move_left()
                elif event.type == MOVE_RIGHT: game.player.move_right()
                elif event.type == JUMP: game.player.jump()
                elif event.type == SLIDE_START: game.player.slide()
                elif event.type == SLIDE_STOP: game.player.stop_slide()

            elif current_state == GameState.GAME_OVER:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        game = GameEngine()
                        current_state = GameState.PLAY

        # 3. Update & 4. Draw
        screen.fill((20, 20, 20))
        
        if current_state == GameState.MENU:
            font = pygame.font.SysFont(None, 60)
            title = font.render("TEMPLE AI RUN", True, (255, 255, 255))
            prompt = pygame.font.SysFont(None, 30).render("Click or Press Any Key to Start", True, (200, 200, 200))
            screen.blit(title, (WIDTH//2 - 180, HEIGHT//2 - 50))
            screen.blit(prompt, (WIDTH//2 - 160, HEIGHT//2 + 20))

        elif current_state == GameState.CALIBRATE:
            font = pygame.font.SysFont(None, 50)
            text = font.render("CALIBRATING...", True, (0, 255, 255))
            screen.blit(text, (WIDTH//2 - 130, HEIGHT//2))

        elif current_state == GameState.PLAY:
            game.update()
            game.draw(screen)
            if game.game_over:
                current_state = GameState.GAME_OVER
            
            # HUD
            fps = fps_counter.get_fps()
            hud_font = pygame.font.SysFont(None, 30)
            screen.blit(hud_font.render(f"FPS: {fps}", True, (200, 200, 200)), (WIDTH - 100, 20))
            screen.blit(hud_font.render(f"GESTURE: {gesture}", True, (255, 255, 0)), (WIDTH - 200, 50))

        elif current_state == GameState.GAME_OVER:
            game.draw(screen) # Keep the final frame
            font = pygame.font.SysFont(None, 80)
            text = font.render("GAME OVER", True, (255, 0, 0))
            retry = pygame.font.SysFont(None, 30).render("Press 'R' to Restart", True, (255, 255, 255))
            screen.blit(text, (WIDTH//2 - 180, HEIGHT//2 - 40))
            screen.blit(retry, (WIDTH//2 - 100, HEIGHT//2 + 40))

        pygame.display.flip()
        clock.tick(60)


    # Cleanup
    camera.stop()
    cv2.destroyAllWindows()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
