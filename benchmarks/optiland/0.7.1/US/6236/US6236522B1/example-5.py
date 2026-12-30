"""Zoom lens, 6 elements, 39.141 to 131.022 mm, f/4.63 to 11.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (2.0, 3.783, 15.657, 9.035804),
    2: (5.448, 7.322, 6.772, 35.204007),
    3: (10.535, 9.099, 1.5, 81.826036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.5477, 0.0001126, 5.7306e-07, -7.3064e-09, 9.2616e-11),
    12: (-1.1911, 3.8644e-05, 2.0444e-07, -2.922e-09, 4.5848e-12),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-36.401, 1.8, 1.78472),  # 1
        (-77.7501, 0.15, None),
        (18.358, 2.3, 1.51823),
        (39.2561, d4, None),
        (31.7158, 2.1, 1.6727),  # 5
        (86.2527, 0.9, None),
        (INF, d7, None),
        (-14.4644, 1.6, 1.78472),
        (-19.0687, 3.2501, None),
        (32.4916, 3.8, 1.34),  # 10
        (-15.0021, d11, None),
        (-11.3878, 1.9, 1.34),
        (41.6406, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236522B1/example-5")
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
