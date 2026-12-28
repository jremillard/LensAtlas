"""US8917456B2/example-3: camera lens, 10 elements, 60 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 60 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.4397, 3.5, (1.48749, 70.2)),  # 1
    (-318.15, 0.1, None),
    (29.0, 4.0, (1.58913, 61.1)),
    (53.9766, 0.1, None),
    (17.5, 4.97, (1.72916, 54.7)),  # 5
    (35.5069, 1.01, (1.6668, 33.1)),
    (12.771, 4.2, None),
    (INF, 2.6, None),  # 8: stop
    (-299.9981, 1.01, (1.59551, 39.2)),
    (17.3358, 3.0, (1.497, 81.5)),  # 10
    (28.4491, 1.68, None),
    (27.0007, 2.8, (1.80348, 40.4)),
    (250.3329, 1.5, None),
    (-437.9348, 1.0, (1.804, 46.6)),
    (24.5065, 3.0, None),  # 15
    (30.1064, 2.42, (1.48749, 70.2)),
    (58.08, 2.0, None),
    (95.5653, 3.41, (1.8061, 40.9)),
    (-57.2401, 20.41, None),
    (INF, 2.85, (1.5168, 64.2)),  # 20
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    12: (-23.71221, -4.311992e-05, 2.603302e-04, -4.515822e-05, 6.428805e-06, -1.97251e-07, -1.055141e-07, 1.579749e-08, -6.668258e-10),
    13: (-100.99996, -7.853603e-06, 6.591844e-05, -1.694469e-05, 2.651641e-06, -2.262231e-07, 4.87396e-08, -8.18312e-09, 4.768882e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917456B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
