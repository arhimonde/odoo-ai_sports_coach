import cv2
import pygame
import numpy as np
import time
from ultralytics import YOLO
from math_utils import calculate_angle

def create_beep_sound(frequency=880, duration=0.2, sample_rate=44100):
    """Generates a simple sine wave beep sound directly in memory using numpy."""
    n_samples = int(round(duration * sample_rate))
    buf = np.zeros((n_samples, 2), dtype=np.int16)
    max_sample = int(32767 * 0.5) # 50% volume
    
    for s in range(n_samples):
        t = float(s) / sample_rate
        val = int(round(max_sample * np.sin(2 * np.pi * frequency * t)))
        buf[s][0] = val # Left channel
        buf[s][1] = val # Right channel
        
    return pygame.sndarray.make_sound(buf)

class BiomechanicsCoach:
    def __init__(self, model_path='yolov8n-pose.pt'):
        # Initialize YOLOv8 Pose model
        self.model = YOLO(model_path)
        
        # Initialize Pygame audio system
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
        
        # Generate our warning beep dynamically
        self.beep_sound = create_beep_sound()
        
        # To avoid spamming the sound every frame, we implement a simple cooldown
        self.last_beep_time = 0
        self.beep_cooldown = 1.0 # 1 second between beeps

    def run(self):
        """Main loop for the coach using OpenCV VideoCapture."""
        print("Starting AI Sports Biomechanics Coach...")
        
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open video device.")
            return

        while cap.isOpened():
            success, frame = cap.read()
            if not success:
                print("Failed to grab frame.")
                break
                
            results = self.model(frame, verbose=False)
            
            for result in results:
                if result.keypoints is not None and len(result.keypoints.xy) > 0:
                    keypoints = result.keypoints.xy[0].cpu().numpy()
                    
                    if len(keypoints) >= 17:
                        # Index 12: Right Hip, 14: Right Knee, 16: Right Ankle
                        right_hip = keypoints[12]
                        right_knee = keypoints[14]
                        right_ankle = keypoints[16]
                        
                        if all(coord > 0 for pt in [right_hip, right_knee, right_ankle] for coord in pt):
                            angle = calculate_angle(right_hip, right_knee, right_ankle)
                            
                            # Form-correction Logic
                            if angle < 70.0:
                                # DANGEROUS deep squat: Red Text
                                color = (0, 0, 255) # BGR: Red
                                
                                # Play warning beep if cooldown has expired
                                current_time = time.time()
                                if current_time - self.last_beep_time > self.beep_cooldown:
                                    self.beep_sound.play()
                                    self.last_beep_time = current_time
                            else:
                                # Safe form: Green Text
                                color = (0, 255, 0) # BGR: Green
                            
                            # Draw skeleton circles
                            cv2.circle(frame, (int(right_hip[0]), int(right_hip[1])), 5, (255, 0, 0), -1)
                            cv2.circle(frame, (int(right_knee[0]), int(right_knee[1])), 5, color, -1)
                            cv2.circle(frame, (int(right_ankle[0]), int(right_ankle[1])), 5, (255, 0, 0), -1)
                            
                            # Draw angle text next to the knee
                            cv2.putText(frame, f"{int(angle)} deg", 
                                        (int(right_knee[0]) + 15, int(right_knee[1])), 
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2, cv2.LINE_AA)
            
            # Display real-time annotated feed
            cv2.imshow('AI Sports Biomechanics Coach', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    coach = BiomechanicsCoach()
    coach.run()
