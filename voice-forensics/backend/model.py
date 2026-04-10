import numpy as np

def predict(features):
    # Dummy logic (replace later with ML model)
    score = float(np.var(features))

    if score < 20:
        return "synthetic", score
    else:
        return "real", score