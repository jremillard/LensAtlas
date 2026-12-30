"""Miniature camera lens, 4 elements, 9.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-0.18, 0.00133, -0.0012, 0.00144, -0.00172, 0.000906, -0.000235, 2.32e-05),
    5: (25.1, 0.0182, -0.00552, 0.000708, 0.000584, 7.92e-05, -0.000236, 6.13e-05),
    6: (99.0, -0.0321, 0.0143, -0.00197, -0.000448, 0.000123, -5.25e-05, 3.04e-05),
    7: (-0.391, -0.066, 0.0387, -0.012, -0.000544, -0.00221, 0.00126, 0.0),
    8: (-52.1, 0.0471, -0.0266, 0.0138, -0.00776, -0.000438, 0.000855, 1.1e-05),
    9: (-72.8, -0.0108, -0.00208, -0.00587, 0.00623, -0.00248, 7.56e-05, 9.39e-05),
    10: (0.426, -0.112, -0.00372, -0.00678, 0.00826, -0.00312, 2.47e-05, 5.47e-13),
    11: (0.509, -0.0667, -0.0163, 0.0155, -0.00531, 0.000172, 0.000152, 6.41e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.544, 1.6349),  # 1
    (INF, 1.544, 1.6349),
    (INF, 1.1194, None),
    (3.0, 1.4, 1.535),
    (-8.8982, 0.1481, None),  # 5
    (-250.0, 0.6926, 1.615),
    (2.6655, 0.3965, None),
    (-6.9257, 0.9734, 1.6714),
    (-9.1355, 0.04, None),
    (2.1, 0.7968, 1.615),  # 10
    (2.4196, 4.0062, None),
    (INF, 0.21, 1.5441),
    (INF, 1.16, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768350B2/table-13")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
