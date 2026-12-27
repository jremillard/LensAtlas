"""US9277106B2/embodiment-3: camera lens, 6 elements, 28.13 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4  # not given in the patent
EPD = 28.13 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.79, 0.75, (1.617, 31)),  # 1
    (12.24, 1.73, (1.773, 49.62)),
    (35.7, 1.82, None),
    (INF, 6.2, None),  # 4: stop
    (-7.33, 0.75, (1.689, 31.16)),  # 5
    (-28.75, 0.3, None),
    (-32.58, 2.34, (1.773, 49.62)),
    (-12.69, 0.2, None),
    (14.79, 4.05, (1.773, 49.46)),
    (-23.15, 1.2, None),  # 10
    (-36.07, 0.85, (1.821, 42.7)),
    (23.88, 18.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0879, -2.3698e-04, 1.609e-05, -5.8006e-07, 8.7765e-09),
    6: (0.0, -4.8513e-04, 1.8175e-05, -3.9395e-07, 4.133e-09),
    9: (0.2115, -1.6322e-04, 5.7318e-07, -1.3319e-08, 4.8852e-11),
    10: (0.0, 3.8232e-04, -7.9918e-06, 7.931e-08, -3.5939e-10),
    12: (0.0, -1.6801e-04, 4.7996e-06, -6.2591e-08, 2.9945e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9277106B2/embodiment-3")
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
