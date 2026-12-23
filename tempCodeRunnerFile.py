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