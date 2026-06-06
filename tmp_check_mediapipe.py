import mediapipe as mp

print('mediapipe module file:', mp.__file__)
print('mediapipe has solutions:', hasattr(mp, 'solutions'))
print('mediapipe __version__:', getattr(mp, '__version__', None))

