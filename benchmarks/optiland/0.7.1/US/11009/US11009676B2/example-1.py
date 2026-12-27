"""US11009676B2/example-1: camera lens, 11 elements, 25.766 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 25.766 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.49545, 1.0, (1.7725, 49.6)),  # 1
    (27.669, 21.482, None),
    (50.50962, 4.562, (1.83481, 42.72)),
    (-125.73063, 1.78, None),
    (21.16426, 9.795, (1.59522, 67.73)),  # 5
    (-28.9522, 0.81, (1.53172, 48.84)),
    (12.96142, 5.184, None),
    (INF, 4.414, None),  # 8: stop
    (-13.49552, 0.8, (1.801, 34.97)),
    (79.02192, 6.237, (1.59522, 67.73)),  # 10
    (-20.16565, 0.2, None),
    (-212.8463, 3.504, (1.6516, 58.55)),
    (-33.02585, 0.2, None),
    (82.58302, 5.925, (1.6516, 58.55)),
    (-42.53843, 0.1, None),  # 15
    (22.68328, 5.49, (1.84666, 23.78)),
    (17.02745, 2.255, None),
    (53.2044, 7.0, (1.618, 63.33)),
    (-18.76501, 4.869, (1.61293, 37)),
    (2798710.75014, 5.0, None),  # 20
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.279, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11009676B2/example-1")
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
