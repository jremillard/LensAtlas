"""US7903349B2/example-1: camera lens, 5 elements, 6.53 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.53 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.06, 1.0, (1.51823, 58.9)),  # 1
    (5.32, 2.96, None),
    (-90.88, 1.71, (1.83481, 42.7)),
    (-10.16, 0.2, None),
    (8.204, 3.09, (1.83481, 42.7)),  # 5
    (-30.64, 0.1, None),
    (INF, 1.1, None),  # 7: stop
    (-22.23, 0.79, (1.92286, 18.9)),
    (5.557, 0.47, None),
    (9.699, 2.59, (1.83481, 42.7)),  # 10
    (-8.053, 7.43, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7903349B2/example-1")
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
