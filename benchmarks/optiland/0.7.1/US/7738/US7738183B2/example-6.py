"""Zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.56 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (20.87, 3.36, 5.08, 0.500118),
    2: (5.51, 14.14, 4.61, 0.490169),
    3: (2.03, 25.79, 3.27, 0.471435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.66441, 0.000893016, 1.53043e-06, -7.01058e-08, 1.73458e-09),
    8: (-0.342295, -2.59129e-05, 5.83696e-07, -6.75585e-08, 7.25435e-11),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (27.325, 1.8, 1.883),  # 1
        (5.347, 2.55, None),
        (9.218, 1.75, 1.92286),
        (15.325, d4, None),
        (INF, 0.4, None),  # 5
        (9.34, 1.5, 1.48749),
        (31.471, 0.1, None),
        (6.49, 2.5, 1.83307),
        (-11.055, 0.85, 1.8061),
        (4.668, 0.7, None),  # 10
        (16.282, 1.3, 1.53172),
        (-21.966, d12, None),
        (21.183, 1.2, 1.83307),
        (-588.189, d14, None),
        (INF, 1.0, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7738183B2/example-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
