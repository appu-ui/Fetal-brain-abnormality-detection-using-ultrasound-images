import os
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
import tensorflow as tf
from tensorflow.keras.models import load_model
import numpy as np

model = load_model("models/best_model2.keras")
last_conv_layer_name = "block14_sepconv2"

grad_model = tf.keras.models.Model(
    [model.inputs], [model.get_layer(last_conv_layer_name).output, model.output]
)

img_array = np.random.rand(1, 299, 299, 3).astype('float32')

outputs = grad_model(img_array)
print(f"outputs type: {type(outputs)}")
if isinstance(outputs, (list, tuple)):
    for i, out in enumerate(outputs):
        print(f"outputs[{i}] type: {type(out)}")
        if isinstance(out, (list, tuple)):
            print(f"outputs[{i}] length: {len(out)}")

last_conv_layer_output, preds = outputs
print(f"type of preds: {type(preds)}")
if type(preds) in [list, tuple]:
    print(f"preds: {preds}")
else:
    print(f"preds shape: {preds.shape}")
