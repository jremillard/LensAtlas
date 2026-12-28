"""US12287533B2/table-1: wide-angle lens, 7 elements, 2.066 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.066 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.2714, 1.1031, (1.78, 49.62)),  # 1
    (5.2036, 3.4087, None),
    (15.75, 0.9, (1.79, 47.25)),
    (4.433, 2.0714, None),
    (162.3933, 4.26, (1.49, 71.4)),  # 5
    (5.8889, 1.9368, None),
    (INF, 0.0, None),  # 7: stop
    (4.8705, 2.17, (1.67, 56.12)),
    (-8.6212, 1.7421, None),
    (4.67, 2.7, (1.5, 82.1)),  # 10
    (-3.15, 0.9, (1.77, 25.73)),
    (6.83, 0.422, None),
    (4.9, 2.09, (1.59, 61.12)),
    (-21.5574, 0.1485, None),
    (INF, 0.55, (1.52, 64.21)),  # 15
    (INF, 1.6805, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.1083, 9.5353e-04, -4.4066e-05, -5.7293e-08, 2.3944e-08, 2.8166e-10),
    4: (-0.1, 1.9106e-03, 5.3923e-05, -4.8911e-07, -1.6732e-07, -7.3545e-10),
    8: (0.8057, -1.3057e-03, -2.4559e-05, 6.6165e-09, -7.4881e-09, 1.0546e-07),
    9: (-15.5425, -1.7463e-03, 2.6432e-04, 1.1092e-05, -4.3984e-06, 5.3271e-07),
    13: (-1.0, -1.7299e-03, -1.8049e-04, 3.6232e-05, -6.5997e-06, 2.1777e-07),
    14: (-135.0504, 1.4724e-03, -2.9475e-04, 4.5532e-05, -6.5758e-06, 3.1989e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12287533B2/table-1")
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
