"""
EmotionDetection package.

This package exposes the emotion_detector function, which uses the
Watson NLP Emotion Predict service to analyze text.
"""

from .emotion_detection import emotion_detector

__all__ = ["emotion_detector"]
