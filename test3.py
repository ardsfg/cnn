import boardclaude as bc
import parsedata
import os


directory = os.fsencode("/Users/ray/cnn/9d")
pd = parsedata.parseData(directory)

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

for i in pd.data:
    print(i[0])