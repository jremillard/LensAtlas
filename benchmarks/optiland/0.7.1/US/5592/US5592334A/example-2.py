"""Zoom lens, 6 elements, 36.2 to 67.5 mm, f/4.7 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (3.474, 13.426, 9.868741),
    2: (7.767, 9.133, 19.39677),
    3: (11.33, 5.57, 32.01648),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 8.5604e-05, -4.0008e-07, 1.2902e-08),
    12: (0.0, 8.4765e-05, 2.058e-08, 9.5184e-10),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (13.438, 1.2, 1.80518),  # 1
        (10.789, 0.5, None),
        (10.817, 3.62, 1.48749),
        (29.751, d4, None),
        (INF, 2.1, None),  # 5
        (-8.381, 1.0, 1.834),
        (-13.72, 0.68, None),
        (-30.872, 1.8, 1.51118),
        (-11.146, 0.2, None),
        (-88.074, 2.3, 1.51823),  # 10
        (-14.084, d11, None),
        (-14.191, 1.7, 1.56873),
        (209.277, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5592334A/example-2")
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
