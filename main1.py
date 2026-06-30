import numpy as np
import matplotlib.pyplot as plt
from matplotlib import colors
from matplotlib.ticker import PercentFormatter
np.random.seed(23685752)
npoints = 10000
nbins = 20
x = np.random.randn(npoints)
y = .8**x + np.random.randn(npoints) + 25
figure, axis = plt.subplots(1,1, figsize = (10,7), tight_layout = True)
axis.hist(x, bins = nbins)
plt.show()