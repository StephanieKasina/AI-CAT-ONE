# Task 1b - Distinguish Digits 0-9 using MNIST

import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt

print("=== TASK 1B - DIGIT RECOGNITION ===")

# Step 1: Load Dataset
print("\nStep 1: Loading MNIST Dataset...")
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

# Step 2: Normalize
print("Step 2: Normalizing data...")
x_train, x_test = x_train / 255.0, x_test / 255.0

# Step 3: Build Model
print("Step 3: Building AI Model...")
model = tf.keras.models.Sequential([
    tf.keras.layers.Flatten(input_shape=(28, 28)),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(10, activation='softmax')
])

# Step 4: Compile
print("Step 4: Compiling Model...")
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Step 5: Train
print("\nStep 5: Training Model (this may take a few minutes)...")
model.fit(x_train, y_train, epochs=5, validation_split=0.1)

# Step 6: Evaluate
print("\nStep 6: Evaluating Model...")
test_loss, test_acc = model.evaluate(x_test, y_test)
print(f"\nTest Accuracy: {test_acc:.4f} ({test_acc*100:.2f}%)")

# Step 7: Predict sample digits
print("\nStep 7: Predicting sample digits...")
for i in range(5):
    sample = x_test[i]
    prediction = model.predict(sample.reshape(1, 28, 28), verbose=0)
    predicted = np.argmax(prediction)
    actual = y_test[i]
    print(f"  Image {i+1}: Predicted = {predicted}, Actual = {actual}, {'CORRECT ✓' if predicted == actual else 'WRONG ✗'}")

# Step 8: Show one image
print("\nStep 8: Displaying sample image...")
sample = x_test[0]
prediction = model.predict(sample.reshape(1, 28, 28), verbose=0)
plt.figure(figsize=(4, 4))
plt.imshow(sample, cmap='gray')
plt.title(f"Predicted: {np.argmax(prediction)} | Actual: {y_test[0]}")
plt.axis('off')
plt.show()

print("\n=== TASK 1B COMPLETE ===")