"""Zoom lens, 9 elements, 39 to 102 mm, f/4.26 to 8.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d16
    1: (4.221, 14.9943, 8.997035),
    2: (16.1911, 7.0434, 27.312164),
    3: (25.9893, 1.3371, 55.114161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.9242e-06, -8.7733e-08, 1.4937e-10, -1.7e-11),
    11: (0.0, 2.9727e-05, -1.0938e-07, 2.7302e-09, -3.1071e-11),
    15: (-0.3437, 1.406e-05, -1.853e-08, -6.1387e-11, -3.813e-13),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (98.2298, 1.5, 1.80518),  # 1
        (53.2737, 0.15, None),
        (36.746, 3.0, 1.6968),
        (170.0233, d4, None),
        (-20.8175, 2.0, 1.84666),  # 5
        (-11.9217, 1.324, 1.8044),
        (-69.0696, 0.7, None),
        (INF, 3.207, None),
        (23.468, 3.0, 1.80518),
        (12.6265, 5.65, 1.617),  # 10
        (-22.0127, d11, None),
        (-41.8686, 1.5, 1.60311),
        (-71.903, 3.5, 1.5927),
        (-19.9669, 3.983, None),
        (-14.4128, 1.5, 1.72916),  # 15
        (541.6962, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5646787A/embodiment-4")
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
