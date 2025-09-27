
import tensorflow as tf

# Update these paths to your actual dataset locations
train_path = "data/train"
val_path = "data/val"
test_path = "data/test"

# Load training dataset
train_ds = tf.keras.utils.image_dataset_from_directory(
    train_path,
    image_size=(224, 224),
    batch_size=32
)

# Load validation dataset
val_ds = tf.keras.utils.image_dataset_from_directory(
    val_path,
    image_size=(224, 224),
    batch_size=32
)

# Load test dataset
test_ds = tf.keras.utils.image_dataset_from_directory(
    test_path,
    image_size=(224, 224),
    batch_size=32
)
