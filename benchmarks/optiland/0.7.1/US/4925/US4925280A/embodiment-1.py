"""Zoom lens, 8 elements, 9 to 54 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d9, d10, d16
    1: (3.0, 36.286, 4.117, 16.053619),
    2: (21.518, 17.767, 2.224, 17.946696),
    3: (38.322, 0.963, 6.134, 14.036974),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -9.44e-05, 3.4884e-07, -6.0372e-09),
    16: (0.0, 0.00048452, 9.4968e-06, 1.0157e-07),
}  # fmt: skip


def rows(d5, d9, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (121.1072, 2.0, 1.80518),  # 1
        (44.1086, 8.4998, 1.56965),
        (-122.6307, 0.1419, None),
        (31.8845, 3.9995, 1.6935),
        (56.2973, d5, None),  # 5
        (-26.7372, 0.6877, 1.883),
        (15.6181, 8.0922, None),
        (-31.0794, 1.4993, 1.84666),
        (-19.4162, d9, None),
        (INF, d10, None),  # 10
        (8.7754, 7.1794, 1.7495),
        (-51.2152, 0.4472, None),
        (-22.9857, 0.5, 1.84666),
        (7.0609, 0.3918, None),
        (7.4864, 2.1077, 1.60311),  # 15
        (-91.9629, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4925280A/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
