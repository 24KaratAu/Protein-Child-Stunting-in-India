import pandas as pd

reader = pd.io.stata.StataReader("IAKR7EDT/IAKR7EFL.DTA")
var_labels = reader.variable_labels()

print(var_labels.get('v414o'))

# code to confirm the code for pulses