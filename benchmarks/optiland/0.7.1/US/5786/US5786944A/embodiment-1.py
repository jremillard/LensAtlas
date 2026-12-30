"""Zoom lens, 6 elements, 102 to 195 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13
    1: (14.039, 1.0, 22.688, 35.469287),
    2: (24.553, 1.0, 12.138, 63.975848),
    3: (33.196, 1.0, 3.2, 104.571962),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -2.6445e-05, 0.0, -1.0097e-07, 0.0, 3.524e-10, 0.0, -4.1137e-12, 0.0, 1.2761e-14, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -2.7677e-05, 0.0, -1.2567e-07, 0.0, 2.8046e-10, 0.0, -4.8853e-12, 0.0, 2.2406e-14, 0.0, 8.0357e-20, 0.0, 1.7989e-21),
    10: (0.0, -8.1495e-05, 2.7205e-05, -2.8129e-06, 1.3213e-07, -6.2289e-11, -6.2048e-10, -1.6606e-12, -1.5232e-12, 7.7273e-15, 9.8806e-15, 1.4722e-19, 7.8203e-20, 6.1697e-21, 3.5458e-22),
    11: (0.0, -7.32e-05, 1.67e-05, -9.9e-07, -1.53e-08, 4.81e-10, -2.33e-10, -1.73e-11, 7.43e-13, 2.99e-14, -5.86e-17, -3.83e-19, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-169.365, 2.0, 1.74),  # 1
        (-1306.472, 0.971, None),
        (45.676, 5.0, 1.48749),
        (-1437.442, d4, None),
        (28.504, 5.0, 1.71736),  # 5
        (21.194, 4.934, None),
        (-113.038, 9.798, 1.48749),
        (-22.848, d8, None),
        (INF, d9, None),
        (-32.993, 3.0, 1.7552),  # 10
        (-24.878, 2.5, None),
        (-23.411, 1.0, 1.72),
        (-131.625, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786944A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
