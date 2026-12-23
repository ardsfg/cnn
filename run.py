import numpy as np
import board
import os
import tensorflow as tf
import parsedata
import boardclaude as bc
import model
from tqdm import tqdm

directory = os.fsencode("/Users/ray/cnn/9d")

pd = parsedata.parseData(directory)
pd.parseAll()
# pd.shuffle()
print(tf.config.list_physical_devices('GPU'))
print(len(tf.config.list_physical_devices('GPU')) > 0)

train_data = []
train_label = []
for i in pd.data:
    train_data.append(i[0])
    if(i[1] == 1):
        train_label.append(1)
    else:
        train_label.append(0)

train_data = np.array(train_data)
train_label = np.array(train_label)
print(train_data.shape)
print(train_label.shape)


def build_cnn_model():
    cnn_model = tf.keras.Sequential([
        tf.keras.layers.Conv2D(64, (5, 5), activation = 'relu', padding = 'same', use_bias = True, input_shape = (19, 19, 4)),
        tf.keras.layers.MaxPool2D(pool_size=(2, 2), strides=(1, 1), padding='same'),
        tf.keras.layers.Conv2D(64, (5, 5), activation='relu', padding = 'same', use_bias=True),
        tf.keras.layers.MaxPool2D(pool_size=(2, 2), strides=(1, 1), padding='same'),
        tf.keras.layers.Conv2D(64, (5, 5), activation='relu', padding = 'same', use_bias=True),
        tf.keras.layers.MaxPool2D(pool_size=(2, 2), strides=(1, 1), padding='same'),
        tf.keras.layers.MaxPool2D(pool_size=(2, 2), strides=(1, 1), padding='same'),
        tf.keras.layers.Conv2D(48, (5, 5), activation='relu', padding = 'same', use_bias=True),
        tf.keras.layers.MaxPool2D(pool_size=(2, 2), strides=(1, 1), padding='same'),
        tf.keras.layers.Conv2D(48, (5, 5), activation='relu', padding = 'same', use_bias=True),
        tf.keras.layers.MaxPool2D(pool_size=(2, 2), strides=(1, 1), padding='same'),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(64, activation = 'relu'),
        tf.keras.layers.Dense(2, activation = 'softmax')
    ])

    return cnn_model

cnn_model = build_cnn_model()
print(cnn_model.predict(train_data[[0]]))
print(cnn_model.summary())

BATCH_SIZE = 64
EPOCHS = 20

cnn_model.compile(tf.keras.optimizers.Adam(learning_rate=1e-1),
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

cnn_model.fit(train_data, train_label, batch_size=BATCH_SIZE, epochs=EPOCHS)






# model = tf.keras.models.Sequential()
# model.add(tf.keras.layers.Conv2D(64, (5, 5), activation = 'relu', padding = 'same', use_bias = True, input_shape = (19, 19, 4)))
# model.add(tf.keras.layers.Conv2D(64, (5, 5), activation='relu', padding = 'same', use_bias=True))
# model.add(tf.keras.layers.Conv2D(64, (5, 5), activation='relu', padding = 'same', use_bias=True))
# model.add(tf.keras.layers.Conv2D(48, (5, 5), activation='relu', padding = 'same', use_bias=True))
# model.add(tf.keras.layers.Conv2D(48, (5, 5), activation='relu', padding = 'same', use_bias=True))
# model.add(tf.keras.layers.Conv2D(1, (5, 5), activation='relu', padding = 'same', use_bias=True))
# model.add(tf.keras.layers.Flatten())
# model.add(tf.keras.layers.Dense(64, activation = 'relu'))
# model.add(tf.keras.layers.Dense(2, activation = 'softmax'))
# model.summary()

# model.compile(optimizer = 'adam', loss = 'sparse_categorical_crossentropy', metrics=['accuracy'])

# model.fit(input, output, epochs = 10)
