"""US9986157B2/embodiment-1: camera lens, 6 elements, 6.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 6.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.53, 2.45, (1.7148, 47.3)),  # 1
    (5.13, 2.52, None),
    (-13.72, 2.5, (1.7552, 27.6)),
    (-8.7, 4.34, None),
    (5.41, 2.04, (1.5646, 61.6)),  # 5
    (-10.63, 0.27, None),
    (INF, 1.04, None),  # 7: stop
    (-5.04, 1.53, (1.7187, 29.2)),
    (7.67, 0.36, None),
    (-51.17, 1.37, (1.6167, 60.5)),  # 10
    (-5.64, 0.2, None),
    (18.39, 1.53, (1.6264, 59.1)),
    (-11.56, 7.28, None),
    (INF, 0.4, (1.5163, 64.1)),
    (INF, 0.15, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9986157B2/embodiment-1")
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
