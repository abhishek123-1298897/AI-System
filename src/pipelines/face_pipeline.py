
import dlib
import numpy as np
import face_recognition_models
from sklearn.svm import SVC
import streamlit as st

from src.database.db import get_all_students


# Load Dlib models
@st.cache_resource
def load_dlib_models():

    detector = dlib.get_frontal_face_detector()

    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )

    return detector, sp, facerec


# Generate face embeddings
def get_face_embeddings(image_np):

    detector, sp, facerec = load_dlib_models()

    faces = detector(image_np, 1)

    encodings = []

    for face in faces:

        shape = sp(image_np, face)

        face_descriptor = facerec.compute_face_descriptor(
            image_np, shape, 1
        )

        encodings.append(np.array(face_descriptor))

    return encodings


# Train SVM classifier
@st.cache_resource
def get_train_model():

    X = []
    Y = []

    student_db = get_all_students()

    if not student_db:
        return None

    for student in student_db:

        embedding = student.get("face_embedding")
        student_id = student.get("student_id")

        if embedding is not None and student_id is not None:

            X.append(np.array(embedding, dtype=np.float64))
            Y.append(student_id)

    if len(X) == 0:
        return None

    # At least two different students are required for SVM
    if len(set(Y)) < 2:
        return {
            "clf": None,
            "X": X,
            "Y": Y
        }

    clf = SVC(
        kernel="linear",
        probability=True,
        class_weight="balanced"
    )

    clf.fit(X, Y)

    return {
        "clf": clf,
        "X": X,
        "Y": Y
    }


# Train classifier
def train_classifier():

    st.cache_resource.clear()

    model_data = get_train_model()

    return bool(model_data and model_data["X"])


# Predict attendance
def predict_attendance(class_image_np):

    encodings = get_face_embeddings(class_image_np)

    detected_student = {}

    model_data = get_train_model()

    if not model_data:
        return detected_student, [], len(encodings)

    clf = model_data["clf"]

    X_train = model_data["X"]
    Y_train = model_data["Y"]

    all_students = sorted(set(Y_train))

    for encoding in encodings:

        best_match_score = float("inf")
        predicted_id = None

        # Use SVM when at least two students are available
        if clf is not None:

            predicted_id = clf.predict([encoding])[0]

            # Find the closest training embedding
            for i, train_embedding in enumerate(X_train):

                distance = np.linalg.norm(
                    train_embedding - encoding
                )

                if distance < best_match_score:
                    best_match_score = distance
                    predicted_id = Y_train[i]

        else:

            for i, train_embedding in enumerate(X_train):

                distance = np.linalg.norm(
                    train_embedding - encoding
                )

                if distance < best_match_score:
                    best_match_score = distance
                    predicted_id = Y_train[i]

        # Face recognition threshold
        resemblance_threshold = 0.6

        if (
            predicted_id is not None
            and best_match_score <= resemblance_threshold
        ):
            detected_student[predicted_id] = True

    return detected_student, all_students, len(encodings)
