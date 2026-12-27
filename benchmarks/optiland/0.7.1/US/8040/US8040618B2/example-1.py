"""US8040618B2/example-1: camera lens, 6 elements, 4.74 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.74 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.78, 2.1, (1.7725, 49.6)),  # 1
    (2.891, 1.8, None),
    (26.77, 2.5, (2.0033, 28.3)),
    (-7.428, 0.1, None),
    (INF, 1.45, None),  # 5: stop
    (-10.71, 0.81, (1.92286, 18.9)),
    (11.19, 0.75, None),
    (INF, 2.31, (1.741, 52.6)),
    (-5.705, 0.2, None),
    (11.75, 2.89, (1.72916, 54.7)),  # 10
    (-8.062, 1.04, None),
    (-6.052, 0.65, (1.92286, 18.9)),
    (-10.02, 4.95, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8040618B2/example-1")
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
