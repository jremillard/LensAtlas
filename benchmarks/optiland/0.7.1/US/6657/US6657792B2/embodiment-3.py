"""Zoom lens, 8 elements, 39.3 to 170 mm, f/4.2 to 12.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d14
    1: (2.49, 3.1, 15.06, 10.31885),
    2: (12.31, 3.1, 5.24, 44.16919),
    3: (12.46, 0.5, 7.69, 36.91902),
    4: (17.64, 0.5, 2.51, 83.31591),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 7.8571e-05, -1.3367e-07, 0.0),
    11: (0.0, 8.1437e-05, -2.4992e-07, 6.9077e-09),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-26.785, 1.5, 1.84666),  # 1
        (-46.643, 0.1, None),
        (52.378, 2.9, 1.6968),
        (-52.378, d4, None),
        (-24.922, 1.5, 1.7859),  # 5
        (14.011, 3.31, 1.80518),
        (57.831, d7, None),
        (14.286, 1.5, 1.84666),
        (10.0, 4.19, 1.58636),
        (-22.418, d10, None),  # 10
        (636.626, 2.9, 1.58547),
        (-36.701, 3.96, None),
        (-10.417, 1.5, 1.72916),
        (-165.355, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6657792B2/embodiment-3")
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
print(json.dumps(out))
