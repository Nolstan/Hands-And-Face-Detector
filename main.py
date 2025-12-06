import cv2
import mediapipe as mp

# Initialize drawing utils
mp_draw = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands
mp_face_mesh = mp.solutions.face_mesh

# Drawing spec for face mesh
drawing_specs = mp_draw.DrawingSpec(thickness=1, circle_radius=1)

# Capture video
video = cv2.VideoCapture(0)
video.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
video.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Initialize both Hands and FaceMesh
with mp_hands.Hands(max_num_hands=4, min_detection_confidence=0.7, min_tracking_confidence=0.5) as hands, \
     mp_face_mesh.FaceMesh(max_num_faces=2, min_detection_confidence=0.5, min_tracking_confidence=0.5) as face_mesh:

    while True:
        ret, frame = video.read()
        if not ret:
            continue

        frame = cv2.flip(frame, 1)  # Horizontal flip

        # Convert to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb_frame.flags.writeable = False

        # Process hands
        hand_results = hands.process(rgb_frame)
        # Process faces
        face_results = face_mesh.process(rgb_frame)
        rgb_frame.flags.writeable = True

        # Draw hand landmarks
        if hand_results.multi_hand_landmarks:
            for hand_landmarks in hand_results.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        # Draw face landmarks
        if face_results.multi_face_landmarks:
            for face_landmarks in face_results.multi_face_landmarks:
                mp_draw.draw_landmarks(
                    image=frame,
                    landmark_list=face_landmarks,
                    connections=mp_face_mesh.FACEMESH_TESSELATION,
                    landmark_drawing_spec=drawing_specs,
                    connection_drawing_spec=drawing_specs
                )

        # Show combined frame
        cv2.imshow("Face and Hands", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Release resources
video.release()
cv2.destroyAllWindows()
