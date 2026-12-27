"""US9341825B2/example-3: wide-angle lens, 10 elements, 12.36 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # not given in the patent
EPD = 12.36 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.46, 3.352, (1.7725, 49.6)),  # 1
    (13.816, 8.191, None),
    (881.987, 2.964, (1.8045, 39.6)),
    (14.678, 4.677, None),
    (37.699, 3.0, (1.84666, 23.8)),  # 5
    (654.674, 15.689, None),
    (39.542, 0.8, (1.84666, 23.8)),
    (29.233, 3.0, (1.54814, 45.8)),
    (-64.786, 12.741, None),
    (INF, 1.0, None),  # 10: stop
    (13.938, 2.0, (1.497, 81.6)),
    (46.828, 5.971, None),
    (16.096, 2.4, (1.48749, 70.4)),
    (-21.177, 0.8, None),
    (-15.876, 1.2, (1.79952, 42.2)),  # 15
    (12.219, 6.671, (1.48749, 70.4)),
    (-12.135, 1.0, None),
    (-16.671, 1.5, (1.7725, 49.6)),
    (-29.185, 22.062875, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.4781e-05, -2.6604e-07, 1.43137e-09, -3.59785e-12),
    4: (0.0, -3.27993e-05, -4.89322e-07, 1.98776e-09, -9.74853e-12),
    19: (0.0, 5.92566e-05, 2.67946e-07, 2.10245e-10, -9.49002e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341825B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
