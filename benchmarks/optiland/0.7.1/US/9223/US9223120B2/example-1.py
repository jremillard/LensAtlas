"""US9223120B2/example-1: telephoto lens, 12 elements, 1 mm, f/2.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 1 / 2.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.298939, 0.03506, (1.51633, 64.14)),  # 1
    (-0.862653, 0.03974, None),
    (0.935377, 0.04748, (1.497, 81.54)),
    (-0.827006, 0.01015, None),
    (-0.722893, 0.01143, (1.77284, 49.84)),  # 5
    (2.530705, 0.00057, None),
    (0.38448, 0.04612, (1.497, 81.54)),
    (3.829815, 0.08686, None),
    (-0.752628, 0.03224, (1.48008, 68.39)),
    (0.37998, 0.08316, (1.497, 81.54)),  # 10
    (-0.67604, 0.01651, None),
    (8.467449, 0.00847, (1.47999, 58.75)),
    (0.260695, 0.05972, None),
    (INF, 0.11459, None),  # 14: stop
    (0.381278, 0.02742, (1.43875, 94.93)),  # 15
    (-8.05665, 0.03842, None),
    (-2.674288, 0.04362, (1.83001, 32.02)),
    (-0.524911, 0.04523, None),
    (-0.35376, 0.02768, (1.53416, 48.59)),
    (0.212736, 0.0958, None),  # 20
    (0.478661, 0.0601, (1.71979, 55)),
    (-0.196185, 0.02653, (1.55259, 45.14)),
    (-104.47808, 0.05714, None),
    (INF, 0.01314, (1.51633, 64.14)),
    (INF, 0.17906, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223120B2/example-1")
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
