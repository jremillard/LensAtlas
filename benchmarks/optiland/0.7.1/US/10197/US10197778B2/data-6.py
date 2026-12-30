"""Zoom lens, 12 elements, 4.55 to 26.82 mm, f/1.82 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d8, d11, d19, d21, d23
    1: (15.34, 17.64, 4.08, 2.84, 0.61),
    2: (20.43, 1.25, 3.95, 2.32, 12.56),
    3: (3.53, 1.2, 3.77, 1.55, 30.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.56184e-05, 3.77001e-07, -4.93177e-09, -6.61398e-11),
    14: (0.0, 7.28817e-06, 1.02043e-06, -2.06961e-08, 7.28757e-11),
    18: (0.0, -0.000178046, 2.77005e-07, -9.53773e-08, -1.70793e-09),
    19: (0.0, 0.000267227, 5.8856e-06, -3.01472e-07, 1.98075e-09),
}  # fmt: skip


def rows(d8, d11, d19, d21, d23):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (81.184, 1.7, 1.6968),  # 1
        (24.232, 3.3, None),
        (27.212, 1.3, 1.6968),
        (15.792, 9.55, None),
        (-509.58, 0.9, 1.59522),  # 5
        (25.972, 3.97, None),
        (19.772, 1.53, 1.95906),
        (26.298, d8, None),
        (-14.945, 1.0, 1.89286),
        (-13.068, 0.45, 1.6968),  # 10
        (-35.965, d11, None),
        (INF, 0.31, None),
        (10.59, 4.4, 1.58313),
        (-63.791, 0.64, None),
        (13.792, 4.02, 1.497),  # 15
        (-15.737, 0.45, 1.90366),
        (15.45, 1.3, None),
        (9.506, 5.36, 1.4971),
        (60.521, d19, None),
        (36.387, 1.0, 1.95906),  # 20
        (497.918, d21, None),
        (-14.552, 0.6, 1.7495),
        (-58.27, d23, None),
        (INF, 2.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10197778B2/data-6")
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
# From surface 23, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[22:-1])
print(json.dumps(out))
