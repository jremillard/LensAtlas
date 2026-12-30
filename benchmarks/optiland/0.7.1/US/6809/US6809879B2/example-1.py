"""Zoom lens, 6 elements, 4.52153 to 12.8938 mm, f/2.6748 to 4.5245. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d12
    1: (13.11868, 2.53628, 1.4),
    2: (5.07598, 8.72101, 0.50385),
    3: (1.5, 13.15846, 0.9949),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00064687, 7.9816e-06, -2.0304e-06),
    6: (0.0, -0.00095187, -4.3656e-06, -7.0479e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (79.4668, 0.7, 1.7432),  # 1
        (5.0248, 2.0, None),
        (7.7722, 1.8, 1.84666),
        (12.83, d4, None),
        (INF, 1.2, None),  # 5
        (3.819, 2.0, 1.8061),
        (14.0, 0.7, 1.84666),
        (3.2333, 0.4, None),
        (13.6941, 1.3, 1.6935),
        (-13.6343, d10, None),  # 10
        (41.4339, 1.8, 1.48749),
        (-10.813, d12, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),
        (INF, 0.8, None),  # 15
        (INF, 0.75, 1.51633),
        (INF, 1.2098, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6809879B2/example-1")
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
