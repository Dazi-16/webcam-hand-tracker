import cv2
import mediapipe as mp
import time
import sys

class HandGestureApp:
    def __init__(self, debounce_frames=5):
        # Inisialisasi MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1, # Hanya mendeteksi 1 tangan untuk efisiensi
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.mp_draw = mp.solutions.drawing_utils

        # Setup Kamera
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            print("Error: Webcam tidak ditemukan atau tidak dapat diakses.")
            sys.exit(1)

        # Variabel Status dan Debounce
        self.blur_active = False
        self.current_gesture = None
        self.gesture_counter = 0
        self.debounce_frames = debounce_frames
        
        # Variabel FPS
        self.p_time = 0

    def detect_gesture(self, hand_landmarks):
        """
        Menentukan gestur berdasarkan posisi Y dari ujung jari (TIP) 
        dibandingkan dengan sendi bawahnya (PIP).
        """
        # Indeks untuk ujung jari (TIP) dan sendi bawah (PIP) dari Telunjuk hingga Kelingking
        finger_tips = [8, 12, 16, 20]
        finger_pips = [6, 10, 14, 18]
        
        fingers_extended = 0

        # Iterasi 4 jari utama (tanpa jempol untuk penyederhanaan yang lebih stabil)
        for tip, pip in zip(finger_tips, finger_pips):
            # Pada OpenCV, koordinat Y = 0 ada di atas. 
            # Jika Y ujung jari lebih kecil dari Y sendi bawah, jari sedang terbuka/terentang.
            if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[pip].y:
                fingers_extended += 1

        # Logika Pengenalan Gestur
        if fingers_extended == 4:
            return "Open Palm"
        elif fingers_extended == 0:
            return "Fist"
        else:
            return "Unknown"

    def run(self):
        print("Aplikasi berjalan. Tekan 'q' untuk keluar.")
        
        while True:
            success, frame = self.cap.read()
            if not success:
                print("Gagal membaca frame dari webcam.")
                break

            # Mirror frame agar terlihat seperti cermin
            frame = cv2.flip(frame, 1)
            
            # Konversi BGR ke RGB untuk MediaPipe
            img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.hands.process(img_rgb)

            detected_gesture = "Unknown"

            # Jika tangan terdeteksi
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    # Gambar kerangka tangan di frame
                    self.mp_draw.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                    
                    # Kenali gestur
                    detected_gesture = self.detect_gesture(hand_landmarks)

            # --- Mekanisme Debounce ---
            # Mencegah status berkedip cepat jika deteksi tidak stabil dalam 1-2 frame
            if detected_gesture == self.current_gesture:
                self.gesture_counter += 1
            else:
                self.current_gesture = detected_gesture
                self.gesture_counter = 0

            if self.gesture_counter >= self.debounce_frames:
                if self.current_gesture == "Fist":
                    self.blur_active = True
                elif self.current_gesture == "Open Palm":
                    self.blur_active = False

            # --- Terapkan Aksi (Blur) ---
            if self.blur_active:
                # Terapkan Gaussian Blur yang kuat pada seluruh frame
                frame = cv2.GaussianBlur(frame, (99, 99), 0)
                status_text = "BLUR ON"
                text_color = (0, 0, 255) # Merah
            else:
                status_text = "BLUR OFF"
                text_color = (0, 255, 0) # Hijau

            # Tampilkan Teks Status
            cv2.putText(frame, status_text, (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1.5, text_color, 3)

            # --- Kalkulasi dan Tampilkan FPS ---
            c_time = time.time()
            fps = 1 / (c_time - self.p_time) if (c_time - self.p_time) > 0 else 0
            self.p_time = c_time
            cv2.putText(frame, f"FPS: {int(fps)}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

            # Tampilkan Window
            cv2.imshow("Hand Gesture Control", frame)

            # Tombol 'q' untuk keluar
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    app = HandGestureApp(debounce_frames=7)
    app.run()