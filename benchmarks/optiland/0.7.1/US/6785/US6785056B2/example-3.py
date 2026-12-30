"""Zoom lens, 8 elements, 4.51243 to 12.89908 mm, f/2.5234 to 4.5401. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (13.45457, 1.62026, 1.2),
    2: (4.7596, 8.97143, 0.6),
    3: (1.5, 15.03122, 1.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00056426, -1.8014e-05, 7.85e-07),
    8: (0.0, -0.00077896, 5.8597e-06, -1.6485e-06),
    15: (0.0, -0.00035866, 2.0215e-05, -6.7754e-07),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (24.1351, 0.7, 1.7725),  # 1
        (5.9538, 2.1, None),
        (-147.9609, 1.1, 1.52542),
        (74.8539, 0.2, None),
        (11.5684, 1.6, 1.84666),  # 5
        (20.812, d6, None),
        (INF, 1.2, None),
        (6.3335, 1.7, 1.8061),
        (-20.9376, 0.2, None),
        (14.9502, 1.5, 1.7725),  # 10
        (-40.4131, 0.6, 1.84666),
        (4.4044, d12, None),
        (-27.9946, 1.5, 1.48749),
        (-11.0236, d14, None),
        (7.2319, 1.5, 1.58913),  # 15
        (50.0, 0.5, None),
        (INF, 1.6, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2055, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785056B2/example-3")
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
