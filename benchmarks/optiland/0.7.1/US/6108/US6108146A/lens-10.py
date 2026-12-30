"""Zoom lens, 5 elements, 30.9 to 72.82 mm, f/4.87 to 7.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.219, 7.494, 8.69),
    2: (4.211, 5.502, 13.74),
    3: (5.94, 3.773, 19.9),
    4: (7.432, 2.281, 27.44),
    5: (8.713, 1.0, 36.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    8: (-1.07394, 5.5158e-05, 9.3444e-06, -6.9206e-07, 2.4416e-08, -4.2091e-10, 2.7688e-12, 0.0, 0.0),
    9: (-0.23112, 0.00016177, 3.10329e-06, -2.2765e-07, 7.9975e-09, -1.4109e-10, 6.14e-13, 1.2934e-14, -1.2741e-16),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (10.957, 3.26, 1.606),  # 1
        (-56.759, 1.0, 1.762),
        (19.858, 4.0, None),
        (INF, d4, None),
        (-7.718, 1.0, 1.497),  # 5
        (-12.647, 0.25, None),
        (25.924, 4.474, 1.502),
        (-10.179, d8, None),
        (-10.213, 1.7, 1.586),
        (207.317, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6108146A/lens-10")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
