"""US11042013B2/example-2: telephoto lens, 9 elements, 34.4 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 303.0
STOP = 7
EPD = 34.4 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-550.0, 3.0, (1.8061, 33.27)),  # 1
    (-57.17, 0.7, None),
    (39.84, 9.5, (1.804, 46.58)),
    (78.19, 3.89, None),
    (-30.36, 4.5, (1.59551, 39.24)),  # 5
    (28.09, 1.39, None),
    (INF, 2.95, None),  # 7: stop
    (-28.09, 4.5, (1.59551, 39.24)),
    (30.36, 2.17, None),
    (29.06, 4.76, (1.6516, 58.55)),  # 10
    (-29.71, 2.02, None),
    (29.06, 4.76, (1.6516, 58.55)),
    (-29.71, 1.79, None),
    (-20.2, 1.65, (1.5927, 35.31)),
    (20.2, 4.0, None),  # 15
    (38.51, 8.4, (1.603, 65.44)),
    (-38.51, 0.7, None),
    (57.17, 3.0, (1.8061, 33.27)),
    (555.0, 1.73, None),
    (INF, 20.0, (1.58913, 61.14)),  # 20
    (INF, 6.0, None),
    (INF, 1.1, (1.51823, 58.9)),
    (INF, 3.95, None),
    (INF, 0.031491, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11042013B2/example-2")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
