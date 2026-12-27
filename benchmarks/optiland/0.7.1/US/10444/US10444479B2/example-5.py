"""US10444479B2/example-5: camera lens, 22 elements, 19.162 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25
EPD = 19.162 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (100.49843, 2.3, (1.91082, 35.25)),  # 1
    (36.60593, 11.94, None),
    (-170.49497, 2.223, (1.883, 40.76)),
    (123.97991, 11.107, None),
    (78.56359, 4.61, (1.75893, 24.77)),  # 5
    (178.29774, 7.339, None),
    (485.11502, 6.98, (1.497, 81.54)),
    (-96.3807, 3.932, None),
    (99.29681, 2.202, (1.74053, 29.75)),
    (41.15376, 14.425, (1.53775, 74.7)),  # 10
    (-95.75688, 0.12, None),
    (91.65753, 3.847, (1.83648, 44.96)),
    (498.10287, 0.485, None),
    (222.37466, 2.0, (1.43875, 94.66)),
    (-583.00409, 0.475, None),  # 15
    (70.44263, 1.226, (1.91179, 31.76)),
    (27.5349, 5.982, None),
    (-40.31233, 1.326, (1.497, 81.54)),
    (35.38548, 2.12, None),
    (39.75755, 3.723, (1.68206, 29.56)),  # 20
    (-146.86589, 24.793, None),
    (-34.2053, 1.161, (1.6956, 59.05)),
    (85.48479, 2.052, (1.80519, 25.48)),
    (-494.16216, 20.463, None),
    (INF, 1.4, None),  # 25: stop
    (196.89361, 2.718, (1.902, 25.26)),
    (-77.71574, 0.429, None),
    (32.58302, 7.663, (1.43875, 94.66)),
    (-36.33941, 1.16, (1.90366, 31.31)),
    (285.77887, 12.848, None),  # 30
    (-1547.82841, 3.366, (1.80519, 25.48)),
    (-47.18327, 3.514, None),
    (39.27414, 1.823, (1.85478, 24.8)),
    (19.07778, 5.669, (1.6956, 59.05)),
    (86.42178, 0.302, None),  # 35
    (38.85705, 12.749, (1.497, 81.54)),
    (-29.08941, 1.48, (2.001, 29.13)),
    (29.63583, 18.402, None),
    (40.01005, 6.782, (1.53172, 48.84)),
    (-80.05392, 0.0, None),  # 40
    (INF, 2.3, (1.51633, 64.14)),
    (INF, 21.014, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10444479B2/example-5")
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
