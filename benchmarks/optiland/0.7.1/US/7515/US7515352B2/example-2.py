"""Zoom lens, 13 elements, 6.51 to 30.717 mm, f/3.6 to 4.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.33  # no value depends on it

POSITIONS = {  # d10, d15, d21, d28, d32
    1: (1.2007, 12.28671, 8.98726, 2.99322, 0.69976),
    2: (8.2833, 5.20438, 3.72651, 8.25388, 0.700014),
    3: (12.28707, 1.20026, 3.98924, 7.99128, 0.700231),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (2.5552, 2.4624e-05, 1.1575e-07, 9.2219e-10, -5.3632e-12),
    12: (-2.9594, 0.00032752, 0.0, 0.0, 0.0),
    18: (-13.365, 6.2771e-05, -1.8481e-06, -1.9374e-08, 0.0),
    23: (-70.5093, -0.0010413, 7.5063e-05, -3.539e-06, 7.1082e-08),
}  # fmt: skip


def rows(d10, d15, d21, d28, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (31.1465, 1.0, 1.84666),  # 1
        (11.5504, 3.0, None),
        (INF, 6.0, 1.804),
        (INF, 0.0, 1.804),
        (INF, 6.0, 1.804),  # 5
        (INF, 0.2, None),
        (264.1434, 2.1, 1.62263),
        (-20.7136, 0.2, None),
        (16.0315, 2.2, 1.49782),
        (-85.2611, d10, None),  # 10
        (-25.3286, 0.8, 1.8208),
        (9.4152, 1.1, None),
        (-9.9778, 0.8, 1.754998),
        (10.3391, 1.8, 1.84666),
        (-22.0842, d15, None),  # 15
        (INF, 0.2, None),
        (7.5735, 2.2, 1.62263),
        (-33.3358, 0.2, None),
        (7.1359, 2.3, 1.603001),
        (-8.5676, 0.8, 1.882997),  # 20
        (5.4802, d21, None),
        (7.4365, 2.7, 1.51633),
        (-19.2699, 0.2, None),
        (11.1202, 2.8, 1.49782),
        (-6.9958, 0.8, 1.882997),  # 25
        (7.4978, 0.9, None),
        (8.616, 1.8, 1.48749),
        (466.7448, d28, None),
        (INF, 1.65, 1.54437),
        (INF, 0.5, None),  # 30
        (INF, 0.5, 1.51633),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7515352B2/example-2")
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
