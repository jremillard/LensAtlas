"""Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (14.05, 1.61, 2.28),
    2: (4.69, 7.04, 2.23),
    3: (0.15, 18.69, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000231021, -2.23951e-06, 5.23239e-10, 0.0),
    2: (-1.201, 0.000340112, 8.65082e-06, -2.26912e-07, 0.0),
    6: (0.0, -2.80015e-05, 4.17046e-05, 1.26993e-06, 0.0),
    8: (0.0, 0.000994918, 0.000142001, 7.99058e-06, 0.0),
    11: (0.0, 0.0010862, -0.000260891, 2.94848e-05, 0.0),
    13: (0.0, 9.47444e-05, 1.94588e-06, 1.67866e-07, -9.17638e-09),
    14: (0.0, 0.00015, -3e-06, 0.0, 0.0),
    15: (0.0, -0.000832364, -8.82701e-05, 2.18968e-06, 0.0),
    16: (0.0, -5.77585e-05, -0.000178396, 1.08789e-05, -2.68616e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-35.375, 0.85, 1.85135),  # 1
        (6.288, 1.5, None),
        (10.892, 1.8, 2.5),
        (17.744, d4, None),
        (INF, 0.0, None),  # 5
        (5.033, 1.5, 1.85135),
        (21.321, 0.8, 1.902),
        (6.814, 0.3, None),
        (6.683, 1.58, 2.00069),
        (3.9, 1.8, 1.497),  # 10
        (-21.043, 0.5, None),
        (INF, d12, None),
        (-100.0, 3.02, 1.8044),
        (-14.045, d14, None),
        (-9.8, 0.85, 1.497),  # 15
        (-57.344, 0.1, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8432623B2/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[15:-1])
print(json.dumps(out))
