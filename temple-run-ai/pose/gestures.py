import mediapipe as mp


import time
import numpy as np
from collections import deque

class GestureDetector:

    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.calibration = {
            "shoulder_height": None,
            "torso_height": None,
            "center_x": 0.5,
            "is_calibrated": False
        }
        
        # Smoothing: Moving average for key metrics
        self.history_size = 5
        self.shoulder_y_history = deque(maxlen=self.history_size)
        self.center_x_history = deque(maxlen=self.history_size)
        
        # Cooldowns to prevent rapid-fire events
        self.cooldowns = {
            "MOVE": 0.3,
            "JUMP": 0.8,
            "SLIDE": 0.8
        }
        self.last_event_time = {
            "MOVE": 0,
            "JUMP": 0,
            "SLIDE": 0
        }

    def reset_calibration(self):
        self.calibration["is_calibrated"] = False
        self.calibration["shoulder_height"] = None

    def calibrate(self, results):
        if not results.pose_landmarks:
            return False
            
        landmarks = results.pose_landmarks.landmark
        l_shoulder = landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER]
        r_shoulder = landmarks[self.mp_pose.PoseLandmark.RIGHT_SHOULDER]
        l_hip = landmarks[self.mp_pose.PoseLandmark.LEFT_HIP]
        r_hip = landmarks[self.mp_pose.PoseLandmark.RIGHT_HIP]
        
        self.calibration["shoulder_height"] = (l_shoulder.y + r_shoulder.y) / 2
        self.calibration["torso_height"] = abs(((l_hip.y + r_hip.y) / 2) - self.calibration["shoulder_height"])
        self.calibration["center_x"] = (l_shoulder.x + r_shoulder.x) / 2
        self.calibration["is_calibrated"] = True
        return True

    def detect(self, results):
        if not results.pose_landmarks:
            return "NO PERSON"

        if not self.calibration["is_calibrated"]:
            return "NOT CALIBRATED"

        landmarks = results.pose_landmarks.landmark
        l_shoulder = landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER]
        r_shoulder = landmarks[self.mp_pose.PoseLandmark.RIGHT_SHOULDER]
        l_hip = landmarks[self.mp_pose.PoseLandmark.LEFT_HIP]
        r_hip = landmarks[self.mp_pose.PoseLandmark.RIGHT_HIP]

        # Raw Values
        raw_shoulder_y = (l_shoulder.y + r_shoulder.y) / 2
        raw_center_x = (l_shoulder.x + r_shoulder.x) / 2
        
        # Smoothing
        self.shoulder_y_history.append(raw_shoulder_y)
        self.center_x_history.append(raw_center_x)
        
        smooth_shoulder_y = np.mean(self.shoulder_y_history)
        smooth_center_x = np.mean(self.center_x_history)
        
        torso_ref = self.calibration["torso_height"]
        now = time.time()

        # ----------------------
        # GESTURE LOGIC
        # ----------------------

        # JUMP
        if smooth_shoulder_y < self.calibration["shoulder_height"] - (torso_ref * 0.20):
            if now - self.last_event_time["JUMP"] > self.cooldowns["JUMP"]:
                self.last_event_time["JUMP"] = now
                return "JUMP"

        # SLIDE
        if smooth_shoulder_y > self.calibration["shoulder_height"] + (torso_ref * 0.20):
            return "SLIDE"

        # LEFT
        if smooth_center_x < self.calibration["center_x"] - 0.10:
            if now - self.last_event_time["MOVE"] > self.cooldowns["MOVE"]:
                self.last_event_time["MOVE"] = now
                return "LEFT"

        # RIGHT
        if smooth_center_x > self.calibration["center_x"] + 0.10:
            if now - self.last_event_time["MOVE"] > self.cooldowns["MOVE"]:
                self.last_event_time["MOVE"] = now
                return "RIGHT"

        return "IDLE"