"""US11079569B2/embodiment-1: camera lens, 5 elements, 3.126 mm, f/1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.126 / 1.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.071, 0.4, (1.64, 67.5)),  # 1
    (2.707, 5.198, None),
    (INF, -0.027, None),  # 3: stop
    (29.131, 0.702, (1.77, 49.6)),
    (-15.118, 2.361, None),  # 5
    (-56.593, 0.841, (1.86, 37.6)),
    (-7.798, 0.1, None),
    (8.539, 2.373, (1.62, 63.4)),
    (-4.558, 0.401, (2.01, 17)),
    (-12.555, 4.913, None),  # 10
    (INF, 0.4, (1.52, 54.5)),
    (INF, 0.125, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11079569B2/embodiment-1")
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
