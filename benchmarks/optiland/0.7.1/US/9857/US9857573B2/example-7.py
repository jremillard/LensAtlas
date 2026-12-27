"""US9857573B2/example-7: telephoto lens, 21 elements, 144.132 mm, f/4.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24
EPD = 144.132 / 4.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (205.08632, 2.22, (1.816, 46.62)),  # 1
    (93.67079, 8.13, (1.497, 81.54)),
    (2342.19599, 0.1, None),
    (98.54896, 7.622, (1.497, 81.54)),
    (3673.27806, 69.227, None),  # 5
    (-289.23356, 4.022, (1.74, 28.3)),
    (-36.10761, 1.0, (1.8, 29.84)),
    (-110.09634, 0.8, None),
    (645.8906, 1.01, (1.816, 46.62)),
    (29.78983, 2.851, (1.84666, 23.78)),  # 10
    (54.70693, 2.724, None),
    (-68.62504, 1.0, (1.788, 47.37)),
    (182.50252, 17.784, None),
    (99.12755, 4.088, (1.497, 81.54)),
    (-62.62395, 0.1, None),  # 15
    (54.04337, 3.841, (1.68893, 31.07)),
    (-167.10465, 0.1, None),
    (31.9559, 5.235, (1.43875, 94.94)),
    (-71.94599, 1.0, (2.00069, 25.46)),
    (35.97289, 0.25, None),  # 20
    (21.8329, 6.01, (1.72342, 37.95)),
    (-1067.02913, 1.0, (1.60738, 56.82)),
    (18.31437, 2.848, None),
    (INF, 6.777, None),  # 24: stop
    (35.66698, 5.0, (1.51742, 52.43)),  # 25
    (138.42208, 1.0, None),
    (102.65914, 5.008, (1.51742, 52.43)),
    (-22.15929, 1.0, (1.744, 44.79)),
    (-43.98564, 10.181, None),
    (249.15741, 1.0, (1.72916, 54.68)),  # 30
    (18.44686, 1.34, None),
    (51.46462, 1.01, (1.6516, 58.55)),
    (13.37706, 3.323, (1.83481, 42.72)),
    (30.1109, 4.767, None),
    (-186.41513, 3.668, (1.60342, 38.03)),  # 35
    (-37.12873, 30.154, None),
    (INF, 2.15, (1.54763, 54.99)),
    (INF, 0.7, (1.49784, 54.95)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9857573B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
