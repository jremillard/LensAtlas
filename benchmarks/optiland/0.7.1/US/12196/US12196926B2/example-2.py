"""US12196926B2/example-2: wide-angle lens, 7 elements, 10.6 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 10.6 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.07, 4.8, (1.536, 56)),  # 1
    (7.12, 3.43, None),
    (-40.84, 1.5, (1.583, 59.4)),
    (11.76, 5.45, None),
    (24.16, 2.8, (1.589, 61.2)),  # 5
    (-13.78, 2.92, None),
    (INF, 2.5, None),
    (INF, 2.5, None),  # 8: stop
    (INF, 0.1, None),
    (50.71, 3.0, (1.694, 53.2)),  # 10
    (-14.49, 0.2, None),
    (14.39, 2.95, (1.595, 67.7)),
    (-7.3, 0.81, (2.001, 29.1)),
    (302.78, 2.4, None),
    (74.69, 6.0, (1.536, 56)),  # 15
    (-95.42, 1.6, None),
    (INF, 1.08, (1.517, 64.2)),
    (INF, 0.96, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.03505, -2.866e-04, -2.441e-06, -1.584e-09, 3.108e-10, -1.95e-12),
    2: (0.0, -4.241e-04, -6.171e-06, 4.986e-07, -1.593e-08, 2.373e-10),
    15: (1.0, 9.04e-05, 1.135e-05, -7.992e-07, 3.482e-08, -4.734e-10),
    16: (0.0, -4.157e-03, 1.812e-04, -4.979e-06, 8.383e-08, -5.717e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12196926B2/example-2")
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
