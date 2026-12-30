"""Zoom lens, 12 elements, 39.1 to 130.3 mm, f/4.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d20, d24
    1: (5.0, 15.665, 2.0, 6.930676),
    2: (19.912, 6.905, 8.909, 19.274542),
    3: (24.292, 1.501, 10.248, 53.809953),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 4.8167e-05, 2.6683e-08, 1.6257e-09, -8.4437e-12),
    19: (0.0012, 1.4608e-05, 2.8754e-08, 3.2531e-11, 0.0),
}  # fmt: skip


def rows(d4, d16, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (35.242, 2.0, 1.84666),  # 1
        (29.951, 0.5, None),
        (25.6, 4.5, 1.497),
        (128.617, d4, None),
        (-30.372, 1.0, 1.883),  # 5
        (28.077, 0.98, None),
        (61.121, 1.0, 1.7725),
        (15.648, 0.92, None),
        (20.157, 3.5, 1.78472),
        (-57.101, 1.5, None),  # 10
        (INF, 1.5, None),
        (28.234, 4.0, 1.53172),
        (-36.707, 1.2, None),
        (-165.778, 1.5, 1.80518),
        (16.94, 5.5, 1.56873),  # 15
        (-15.393, d16, None),
        (-54.273, 4.0, 1.7618),
        (-23.97, 2.17, None),
        (-19.193, 2.0, 1.804),
        (322.297, d20, None),  # 20
        (-354.23, 3.5, 1.76182),
        (-34.534, 1.21, None),
        (-25.047, 2.0, 1.804),
        (718.372, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5640276A/example-1")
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
