import pygame

# Custom Pygame Events
MOVE_LEFT = pygame.USEREVENT + 1
MOVE_RIGHT = pygame.USEREVENT + 2
JUMP = pygame.USEREVENT + 3
SLIDE_START = pygame.USEREVENT + 4
SLIDE_STOP = pygame.USEREVENT + 5


class PoseController:
    """
    Bridges the Pose/Gesture detection logic with the Pygame Event System.
    """

    def __init__(self):
        self.last_gesture = "IDLE"
        self.is_sliding = False

    def update(self, gesture):
        """
        Translates a detected gesture string into a Pygame event.
        Ensures events are only triggered once per gesture change (except for continuous ones).
        """
        if gesture == self.last_gesture and gesture not in ["SLIDE"]:
            return

        # Handle State-based Gestures
        if gesture == "LEFT" and self.last_gesture != "LEFT":
            pygame.event.post(pygame.event.Event(MOVE_LEFT))

        elif gesture == "RIGHT" and self.last_gesture != "RIGHT":
            pygame.event.post(pygame.event.Event(MOVE_RIGHT))

        elif gesture == "JUMP" and self.last_gesture != "JUMP":
            pygame.event.post(pygame.event.Event(JUMP))

        # SLIDE is state-dependent
        if gesture == "SLIDE":
            if not self.is_sliding:
                pygame.event.post(pygame.event.Event(SLIDE_START))
                self.is_sliding = True
        else:
            if self.is_sliding:
                pygame.event.post(pygame.event.Event(SLIDE_STOP))
                self.is_sliding = False

        self.last_gesture = gesture
