"""Zoom lens, 9 elements, 4.98 to 37.56 mm, f/2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d11, d13, d19
    1: (0.7, 13.4185, 5.3, 0.885816),
    2: (11.77069, 2.34781, 5.18893, 0.996906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (2.9673, -0.00036411, -3.6187e-06, -1.6171e-07, 1.9847e-09),
    17: (-0.1215, -3.139e-05, -5.1471e-06, -2.5317e-07, -6.9516e-10),
}  # fmt: skip


def rows(d5, d11, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (33.6752, 1.0185, 1.80518),  # 1
        (17.2554, 5.648, 1.60311),
        (-471.2888, 0.185, None),
        (14.6464, 2.963, 1.6968),
        (40.4165, d5, None),  # 5
        (27.2429, 0.463, 1.7725),
        (5.2483, 2.5615, None),
        (-9.7628, 0.463, 1.6968),
        (8.3146, 1.0185, None),
        (10.9307, 1.389, 1.84666),  # 10
        (67.365, d11, None),
        (12.7044, 2.5, 1.58313),
        (-27.535, d13, None),
        (12.9379, 0.463, 1.84666),
        (6.0663, 0.287, None),  # 15
        (6.9707, 3.426, 1.58313),
        (-12.7424, 6.95, None),
        (INF, 4.9075, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5585966A/table-2")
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
print(json.dumps(out))
