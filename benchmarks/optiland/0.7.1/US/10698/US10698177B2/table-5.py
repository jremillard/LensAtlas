"""US10698177B2/table-5: camera lens, 5 elements, 11 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.894, None),  # 1: stop
    (2.395, 1.13, (1.544, 55.95)),
    (5.427, 0.05, None),
    (4.083, 0.659, (1.544, 55.95)),
    (84.737, 0.049, None),  # 5
    (-13.241, 0.249, (1.636, 23.97)),
    (5.95, 1.761, None),
    (-5.065, 0.271, (1.544, 55.95)),
    (13.642, 1.13, None),
    (20.627, 0.613, (1.636, 23.97)),  # 10
    (281.873, 0.1, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 2.782, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.187, -6.61e-03, 2.46e-03, -6.29e-04, 0.0, 0.0, 0.0),
    3: (0.0, -6.25e-03, -5.8e-03, 1.01e-03, 0.0, 0.0, 0.0),
    4: (0.927, 7.86e-03, -1.11e-02, 7.96e-04, 0.0, 0.0, 0.0),
    5: (0.0, -4.42e-03, -4.58e-03, 3.61e-04, 0.0, 0.0, 0.0),
    6: (0.0, 2.54e-02, -1.58e-03, -1.92e-03, 6.51e-04, 0.0, 0.0),
    7: (12.3, 3.3e-02, 2.14e-02, -1.64e-02, 3.88e-03, 0.0, 0.0),
    8: (0.0, 4.27e-02, -3.95e-02, 9.15e-03, -1.26e-03, -5.58e-04, 0.0),
    9: (0.0, 5.42e-02, -2.58e-02, 6.99e-03, -1.94e-03, 2.32e-04, 0.0),
    10: (0.0, -1.78e-02, 6.69e-03, 1.03e-05, -2.28e-04, 4.38e-05, -3.89e-06),
    11: (0.0, -2.45e-02, 7.17e-03, -1.73e-03, 4.24e-04, -4.12e-05, 1.17e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698177B2/table-5")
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
