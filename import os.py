import os
import dlib

file_path = 'shape_predictor_68_face_landmarks.dat'
if not os.path.exists(file_path):
    raise FileNotFoundError(f"The file {file_path} does not exist.")
predictor = dlib.shape_predictor(file_path)
