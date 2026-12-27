"""US9638891B2/example-4: camera lens, 8 elements, 16.011 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.011 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.02553, 3.12, (1.5168, 64.2)),  # 1
    (-69.76214, 0.1, None),
    (10.26887, 3.47, (1.48749, 70.24)),
    (5.83708, 4.95, None),
    (-7.40582, 0.89, (1.52249, 59.83)),  # 5
    (16.27926, 0.78, None),
    (INF, 3.39, (1.71299, 53.87)),
    (-11.64172, 1.5, None),
    (INF, 1.79, None),  # 9: stop
    (INF, 3.77, (1.62041, 60.29)),  # 10
    (-8.141, 2.66, (1.84666, 23.78)),
    (-11.59162, 0.1, None),
    (20.52406, 0.96, (1.59551, 39.24)),
    (8.238, 3.26, (1.497, 81.54)),
    (-281.17808, 14.64, None),  # 15
    (INF, 0.5, (1.51633, 64.14)),
    (INF, 0.998, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638891B2/example-4")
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
