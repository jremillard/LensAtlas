"""US9164261B2/example-4: camera lens, 14 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.920064, 0.4627, (1.59551, 39.24)),  # 1
    (7.618538, 0.0083, None),
    (2.027837, 0.0999, (1.58913, 61.14)),
    (1.2074, 0.4094, None),
    (5.588599, 0.0788, (1.84666, 23.78)),  # 5
    (1.13335, 0.473, None),
    (-2.822154, 1.2088, (1.48749, 70.23)),
    (-1.985425, 0.011, None),
    (1.89277, 0.0719, (1.58313, 59.38)),
    (1.079113, 0.1522, None),  # 10
    (2.679099, 0.7939, (1.72825, 28.46)),
    (52.85015, 0.2274, None),
    (INF, 0.2365, None),  # 13: stop
    (-2.26444, 0.0863, (1.804, 46.57)),
    (1.433702, 0.5781, (1.65412, 39.68)),  # 15
    (-2.043813, 0.0105, None),
    (2.159277, 0.4727, (1.497, 81.54)),
    (-1.896817, 0.1653, None),
    (1.98553, 0.4467, (1.497, 81.54)),
    (-1.388557, 0.0552, (1.804, 46.57)),  # 20
    (-3.147575, 0.1154, None),
    (-104.787839, 0.0621, (1.6398, 34.46)),
    (1.093986, 0.1719, None),
    (1.983428, 0.5685, (1.58913, 61.14)),
    (-0.951036, 0.0621, (1.72825, 28.46)),  # 25
    (-6.017448, 0.2628, None),
    (INF, 0.1188, (1.51633, 64.14)),
    (INF, 0.9329, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9164261B2/example-4")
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
