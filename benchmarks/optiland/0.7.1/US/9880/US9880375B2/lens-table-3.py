"""Zoom lens, 9 elements, 3.1 to 7.99 mm, f/1.26 to 1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d6, d16
    1: (15.79, 6.84, 0.5),
    2: (6.56, 2.74, 2.4),
    3: (0.5, 0.5, 5.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 3.96735e-05, -8.3443e-08, 1.24422e-08, 0.0),
    7: (0.0, -0.000234818, -1.72668e-07, 1.76004e-08, 1.58866e-09),
    8: (0.0, 0.000214493, 2.01999e-06, -3.7424e-08, 3.32619e-09),
    16: (0.0, 0.000241012, 2.48282e-06, 6.17452e-08, -6.56441e-09),
}  # fmt: skip


def rows(d5, d6, d16):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (76.23, 0.85, 1.816),  # 1
        (7.809, 5.74, None),
        (-14.763, 0.8, 1.43875),
        (10.048, 7.5, 1.72047),
        (411.189, d5, None),  # 5
        (INF, d6, None),
        (11.722, 3.2, 1.497),
        (-13.208, 0.15, None),
        (28.84, 2.7, 1.497),
        (-13.831, 0.8, 1.757),  # 10
        (12.765, 0.4, None),
        (14.395, 3.5, 1.59522),
        (-9.848, 0.15, None),
        (212.958, 0.8, 1.6134),
        (4.755, 4.5, 1.59522),  # 15
        (33.776, d16, None),
        (INF, 2.78, 1.51633),
        (INF, 2.5, None),
        (INF, 0.5, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9880375B2/lens-table-3")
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
