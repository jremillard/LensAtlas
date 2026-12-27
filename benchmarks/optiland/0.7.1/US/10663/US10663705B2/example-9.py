"""US10663705B2/example-9: camera lens, 13 elements, 25.77 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 25.77 / 1.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (2001.088, 1.5, (1.51633, 64.14)),  # 1
    (22.789, 8.41, None),
    (35.991, 4.83, (1.95375, 32.32)),
    (1807.6, 0.4, None),
    (50.246, 3.14, (2.00069, 25.46)),  # 5
    (234.306, 1.5, (1.51742, 52.43)),
    (17.304, 9.97, None),
    (-27.245, 3.0, (1.48749, 70.23)),
    (-50.147, 1.5, (1.85478, 24.8)),
    (27.655, 7.47, (1.788, 47.37)),  # 10
    (-52.785, 0.2, None),
    (52.554, 4.4, (1.72916, 54.68)),
    (-88.981, 0.2, None),
    (29.031, 5.3, (1.72916, 54.68)),
    (-494.693, 0.6, None),  # 15
    (INF, 1.2, None),  # 16: stop
    (141.241, 1.2, (1.7847, 26.29)),
    (17.29, 6.71, None),
    (26.523, 3.64, (2.001, 29.13)),
    (164.404, 2.1, None),  # 20
    (130.893, 1.93, (1.68893, 31.07)),
    (19.289, 8.61, None),
    (36.901, 4.45, (1.88202, 37.22)),
    (-69.881, 10.79, None),
    (INF, 4.0, (1.51633, 64.1)),  # 25
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6
    2: (-0.427, 3.69032e-06, -1.58361e-09),
    23: (0.0, -2.78737e-06, -3.91587e-08),
    24: (0.0, -4.39512e-07, -4.96676e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-9")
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
