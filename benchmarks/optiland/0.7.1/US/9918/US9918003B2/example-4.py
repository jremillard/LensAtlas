"""Miniature camera lens, 6 elements, 5.2 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-24.7869, -0.00202166, 5.43003e-05),
    2: (-1.79551, 0.0125374, -4.89811e-05),
    3: (2.24981, 0.00267772, 0.000171832),
    4: (-21.5785, 0.00138585, -4.29296e-05),
    5: (-7.77189, 0.00290232, -0.00123226),
    6: (55.2064, 0.00230902, -0.000938603),
    8: (0.643691, 0.00122013, 0.000362473),
    9: (-69.5418, 0.00379577, 0.000800925),
    10: (-90.0, 0.00532715, 0.00041494),
    11: (13.6769, -0.00297992, 0.0014385),
    12: (-90.0, -0.0216468, 0.000436176),
    13: (14.056, -0.0125552, 0.000578256),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.963, 1.3, 1.62041),  # 1
    (2.063, 3.16, None),
    (5.403, 1.4, 1.5924),
    (-11.15, 0.6, None),
    (-43.751, 0.8, 1.80518),  # 5
    (15.608, 0.1, None),
    (INF, 0.1, None),
    (4.764, 1.2, 1.64),
    (-66.999, 2.94, None),
    (14.404, 1.8, 1.5924),  # 10
    (-9.5, 0.5, None),
    (-17.138, 1.0, 1.84666),
    (11.853, 2.872587, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9918003B2/example-4")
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
