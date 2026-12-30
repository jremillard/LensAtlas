"""Zoom lens, 12 elements, 4.38 to 148.44 mm, f/2.84 to 5.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d21, d24
    1: (0.75, 40.635, 3.942, 6.681, 7.585, 2.08057),
    2: (28.037, 11.28, 9.34, 7.368, 15.12, 2.025662),
    3: (49.136, 1.15, 16.027, 17.893, 6.12, 1.992784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00017853, -3.3354e-06, 2.5327e-08, -7.4264e-11),
    7: (0.0, 0.00019613, -5.9267e-07, 2.3956e-08, -7.5958e-10),
    10: (0.0, -2.3794e-05, -6.683e-07, 5.9809e-09, 0.0),
    12: (-0.46867, -3.0276e-06, 1.2088e-07, 2.9761e-09, 0.0),
    17: (0.0, -5.104e-07, 1.0504e-06, -2.8375e-08, 0.0),
    19: (0.0, -1.0204e-05, -3.1304e-07, 1.1441e-08, 0.0),
}  # fmt: skip


def rows(d5, d10, d16, d18, d21, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (90.833, 1.4, 1.91082),  # 1
        (42.338, 6.186, 1.497),
        (-249.504, 0.1, None),
        (38.969, 4.734, 1.59282),
        (217.347, d5, None),  # 5
        (INF, 1.0, 1.88072),
        (8.757, 4.704, None),
        (-20.461, 0.435, 1.90366),
        (15.722, 3.917, 2.00178),
        (-41.96, d10, None),  # 10
        (INF, 1.2, None),
        (10.082, 3.302, 1.76802),
        (44.087, 0.611, 1.8061),
        (9.756, 0.464, None),
        (19.783, 2.452, 1.59282),  # 15
        (-24.126, d16, None),
        (-65.364, 1.0, 1.688935),
        (91.707, d18, None),
        (17.708, 2.95, 1.58313),
        (-11.595, 0.7, 1.90366),  # 20
        (-26.642, d21, None),
        (INF, 0.43, 1.516798),
        (INF, 1.0, 1.55232),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8228620B2/embodiment-4")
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
