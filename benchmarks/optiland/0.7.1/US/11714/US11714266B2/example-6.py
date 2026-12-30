"""Dot projector lens, 3 lenses, 4.49 mm, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0621, 0.35585, 0.10821, -7.5441, 55.646, -186.05, 308.48, -199.54),
    2: (0.0, 0.28387, 1.1861, -21.432, 215.41, -1089.5, 2785.4, -2789.4),
    3: (-38.456, -3.0789, 28.204, -343.21, 3151.9, -19606.0, 70687.0, -109740.0),
    4: (-1.3158, 0.3563, 2.5123, -50.125, 701.74, -5155.5, 19191.0, -27220.0),
    5: (2.2804, -0.066418, -0.093981, -0.99774, 9.5321, -45.191, 97.618, -85.088),
    6: (-0.3383, -0.039457, 0.061801, -0.85732, 3.426, -7.8876, 9.1688, -4.4784),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0342, 0.5679, 1.62),  # 1
    (7.6737, 0.6731, None),
    (-1.227, 0.28, 1.63),
    (1.2215, 0.7742, None),
    (-2.7467, 0.7349, 1.63),  # 5
    (-0.973, -0.4134, None),
    (INF, 700.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11714266B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
