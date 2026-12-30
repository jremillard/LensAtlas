"""Zoom lens, 17 elements, 13.523 to 31.838 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.68  # no value depends on it

POSITIONS = {  # d2, d9, d12, d23, d26
    1: (0.788, 30.086, 15.901, 3.282, 4.062),
    2: (14.776, 12.294, 7.36, 11.534, 5.231),
    3: (33.139, 2.144, 2.012, 20.825, 9.886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 1.2336e-05, -5.7597e-08, 1.6342e-10, -2.8199e-13, 1.9851e-16),
    6: (0.0, 6.5003e-06, -7.1854e-08, 2.0376e-10, -4.2318e-13, 3.5547e-16),
    13: (0.0, -3.026e-06, -1.4432e-09, 3.0013e-12, -4.6809e-15, 0.0),
    14: (0.0, 3.428e-06, 5.5269e-10, 3.3978e-12, 0.0, 0.0),
    29: (0.0, -4.5744e-05, 8.065e-08, 8.586e-11, -7.2196e-13, 0.0),
    30: (0.0, -3.6175e-05, 1.0279e-07, -1.1269e-11, -4.3564e-13, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d26):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (97.013, 7.289, 1.62299),  # 1
        (224.099, d2, None),
        (112.669, 3.02, 1.834),
        (24.73, 11.606, None),
        (224.633, 2.626, 1.5827),  # 5
        (31.88, 9.311, None),
        (-51.655, 1.983, 1.497),
        (53.348, 6.079, 2.001),
        (INF, d9, None),
        (110.989, 1.72, 1.48749),  # 10
        (42.777, 4.565, 1.801),
        (129.407, d12, None),
        (92.909, 4.571, 1.58313),
        (-168.064, 3.661, None),
        (INF, 5.208, None),  # 15
        (-86.1, 1.969, 1.72047),
        (60.978, 10.476, 1.48749),
        (-60.978, 0.197, None),
        (84.935, 12.129, 1.497),
        (-46.469, 0.197, None),  # 20
        (54.811, 2.101, 1.801),
        (23.483, 12.92, 1.59282),
        (INF, d23, None),
        (259.112, 1.26, 1.762),
        (17.512, 3.836, 1.80518),  # 25
        (27.369, d26, None),
        (29.954, 11.737, 1.497),
        (-29.954, 0.799, None),
        (-95.537, 1.838, 1.8061),
        (-1312.991, 19.85, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11187880B2/example-7")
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
