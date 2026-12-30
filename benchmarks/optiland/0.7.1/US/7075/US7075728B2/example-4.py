"""Zoom lens, 6 elements, 4.78 to 13.68 mm, f/2.88 to 4.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (17.39, 3.8, 1.4, 0.6791234),
    2: (7.13, 6.82, 1.6, 0.668074),
    3: (1.4, 12.47, 1.55, 0.6414136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1.6049, -5.6777e-05, -4.1981e-06, 6.8347e-07, -1.8321e-08, 2.9743e-10),
    4: (-2.7981, -0.00049966, 5.8725e-06, -6.0808e-07, 2.9267e-08, -7.056e-10),
    8: (-0.83559, 0.00049193, -1.1968e-05, -4.6725e-06, 2.5498e-07, 0.0),
    10: (-0.51743, 0.0015774, 6.1806e-05, -3.4171e-05, 2.2481e-06, 0.0),
    12: (-26.74, -0.00027887, 9.5951e-06, -2.9657e-06, 1.8246e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (46.492, 0.8, 1.7725),  # 1
        (5.832, 2.74, None),
        (39.262, 1.95, 1.607),
        (-29.352, d4, None),
        (INF, 0.4, None),  # 5
        (7.593, 1.6, 1.58913),
        (-20.071, 0.2, None),
        (4.138, 1.73, 1.497),
        (36.672, 0.9, 1.607),
        (2.671, d10, None),  # 10
        (12.124, 1.6, 1.525),
        (-23.122, d12, None),
        (INF, 1.46, 1.5488),
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075728B2/example-4")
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
