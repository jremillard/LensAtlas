"""Zoom lens, 17 elements, 12.239 to 97.921 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.61  # no value depends on it

POSITIONS = {  # d5, d12, d23, d26
    1: (0.6, 34.928, 2.4, 4.485),
    2: (22.3, 12.189, 9.868, 12.915),
    3: (51.61, 1.321, 17.863, 12.627),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.5689e-06, 1.3408e-07, -4.4733e-10, 7.1015e-13),
    7: (0.0, -2.8514e-05, 6.4243e-08, 1.9884e-10, 2.2609e-12),
    14: (0.0, -5.3982e-06, -2.45e-08, 5.7642e-12, -3.0015e-14),
    15: (0.0, 2.4015e-05, -2.9581e-08, 2.3042e-11, 0.0),
    23: (0.0, 9.6902e-06, 1.3598e-08, -1.8927e-12, 3.3501e-13),
    27: (0.0, -3.7e-06, 3.8872e-08, -3.7481e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (90.0, 2.3, 1.85478),  # 1
        (65.592, 7.382, 1.497),
        (INF, 0.15, None),
        (59.096, 5.131, 1.497),
        (173.762, d5, None),  # 5
        (464.875, 1.5, 1.88202),
        (14.784, 7.45, None),
        (-20.119, 1.2, 1.618),
        (35.728, 5.0, 2.00069),
        (-33.69, 1.914, None),  # 10
        (-19.739, 1.3, 1.883),
        (-42.267, d12, None),
        (INF, 1.5, None),
        (23.0, 5.0, 1.58313),
        (-262.448, 3.259, None),  # 15
        (43.079, 3.715, 1.497),
        (-41.898, 0.4, None),
        (85.095, 1.0, 1.91082),
        (15.097, 3.279, 1.497),
        (45.596, 1.2, None),  # 20
        (23.87, 0.8, 1.85478),
        (17.905, 5.079, 1.58313),
        (-53.454, d23, None),
        (155.034, 0.9, 1.83481),
        (10.571, 3.278, 1.80809),  # 25
        (17.967, d26, None),
        (59.278, 9.078, 1.497),
        (-17.171, 1.3, 2.001),
        (-22.118, 16.052, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10656398B2/example-3")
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
