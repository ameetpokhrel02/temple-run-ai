class LandmarkExtractor:

    @staticmethod
    def get_landmark(results, index):

        if not results.pose_landmarks:
            return None

        landmark = results.pose_landmarks.landmark[index]

        return landmark.x, landmark.y