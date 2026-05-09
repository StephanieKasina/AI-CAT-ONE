# Task 1a - Download MNIST Dataset
# CCS 2226 Foundations of AI - 2026

import tensorflow as tf

# Download MNIST dataset
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

print("MNIST Dataset Downloaded Successfully!")
print(f"Training samples: {x_train.shape}")
print(f"Test samples: {x_test.shape}")
print(f"Each image size: {x_train.shape[1]}x{x_train.shape[2]} pixels")
print(f"Labels (digits 0-9): {set(y_train)}")