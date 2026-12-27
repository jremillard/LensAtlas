"""US10401593B2/example-4: camera lens, 9 elements, 12.306 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 12.306 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.32605, 1.083, (1.59551, 39.24)),  # 1
    (9.95449, 2.364, None),
    (27.75421, 2.5, (1.56867, 58.27)),
    (8.15865, 7.782, None),
    (30.03253, 4.19, (1.8515, 40.78)),  # 5
    (-19.04516, 1.947, (1.51742, 52.43)),
    (12152868.5454, 10.044, None),
    (INF, 1.16, None),  # 8: stop
    (18.14911, 3.563, (1.7725, 49.6)),
    (-105.13419, 0.619, None),  # 10
    (144.23785, 1.0, (1.84666, 23.78)),
    (13.11875, 1.36, None),
    (-100.0, 4.061, (1.618, 63.33)),
    (-8.37026, 1.0, (1.85026, 32.27)),
    (-16.45248, 0.1, None),  # 15
    (30.75252, 7.0, (1.8515, 40.78)),
    (-69.9777, 13.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 0.839, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 2.1684043e-20, 2.8580317e-05, 1.0933266e-05, -3.941442e-06, -3.0942845e-07, 1.7176164e-07, -5.5695235e-09, -2.9267721e-09, 4.8796545e-10, -1.5224301e-11, -1.1405809e-11, 1.3987927e-12, 1.3091627e-13, -2.24006e-14, -7.5684471e-16, 1.5747319e-16, 1.7647928e-18, -4.2486411e-19),
    4: (0.0, -2.7755576e-18, -5.7408451e-04, 6.2225531e-04, -3.0008983e-04, 3.3980995e-05, 1.7782192e-05, -5.6261782e-06, -1.1178004e-07, 2.309575e-07, -1.4725651e-08, -4.6505765e-09, 4.8765505e-10, 5.0623508e-11, -6.7515145e-12, -2.8627614e-13, 4.4722692e-14, 6.6073596e-16, -1.1620259e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10401593B2/example-4")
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
