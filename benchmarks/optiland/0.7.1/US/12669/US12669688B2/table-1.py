"""US12669688B2/table-1: camera lens, 8 elements, 16.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 16.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.992, 0.88, (1.603, 38)),  # 1
    (13.361, 1.71, None),
    (18.483, 3.84, (1.785, 44.2)),
    (-212.375, 0.3, None),
    (9.281, 5.81, (1.691, 54.8)),  # 5
    (236.409, 0.52, None),
    (INF, 0.58, None),  # 7: stop
    (-57.688, 0.88, (1.688, 31)),
    (6.539, 0.91, None),
    (15.086, 0.88, (1.698, 30.1)),  # 10
    (8.716, 0.74, None),
    (8.938, 4.05, (1.882, 40.7)),
    (-14.313, 0.82, None),
    (-8.645, 0.88, (1.698, 30.1)),
    (8.645, 0.59, None),  # 15
    (10.94, 4.12, (1.882, 40.7)),
    (-16.676, 3.0163, None),
    (INF, 0.4, (1.523, 54.4)),
    (INF, 0.125, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12669688B2/table-1")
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
