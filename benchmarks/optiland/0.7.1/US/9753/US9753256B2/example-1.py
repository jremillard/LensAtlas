"""US9753256B2/example-1: camera lens, 6 elements, 9.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 9.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.7909, 1.71707, (1.58913, 61.1)),  # 1
    (6.0454, 1.74047, None),
    (-159.9013, 2.30188, (1.618, 63.3)),
    (-12.5335, 0.1, None),
    (5.7981, 2.5, (1.883, 40.8)),  # 5
    (11.0398, 1.01055, None),
    (INF, 0.29627, None),  # 7: stop
    (-214.1874, 0.84974, (1.92286, 18.9)),
    (5.714, 0.80286, None),
    (-11.8868, 2.5, (1.883, 40.8)),  # 10
    (-6.907, 0.10068, None),
    (8.0314, 2.30317, (1.618, 63.3)),
    (-60.0, 4.0, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.83638, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-1")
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
