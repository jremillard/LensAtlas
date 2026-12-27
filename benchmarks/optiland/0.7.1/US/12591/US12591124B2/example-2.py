"""US12591124B2/example-2: camera lens, 6 elements, 200 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 200 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 130.0, None),  # 1: stop
    (1828.1, 14.0, (1.4978, 82.57)),
    (-66.7, 18.0, (1.67, 47.14)),
    (-1762.8, 14.0, None),
    (139.8, 19.0, (1.5691, 71.31)),  # 5
    (-384.9, 23.0, None),
    (219.5, 20.0, (1.7552, 27.57)),
    (-438.5, 0.5, None),
    (80.2, 19.0, (1.4978, 82.57)),
    (-118.8, 20.0, (1.6541, 39.68)),  # 10
    (42.7, 103.01, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12591124B2/example-2")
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
