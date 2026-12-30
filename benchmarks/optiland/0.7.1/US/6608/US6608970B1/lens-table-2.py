"""Zoom lens, 8 elements, 39.3 to 122.25 mm, f/5.6 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (11.7, 8.670493),
    2: (5.37, 32.1032),
    3: (1.78, 73.42458),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 7.101e-05, -1.6049e-07, 2.6141e-08, -6.7347e-10, 4.2686e-12),
    11: (0.0, 1.6346e-05, -7.1488e-07, 1.4268e-08, -1.9005e-10, 0.0),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.4636, 2.0867, 1.651),  # 1
        (67.6527, 1.4926, None),
        (-17.5956, 2.1224, 1.83481),
        (15.0282, 3.5931, 1.48749),
        (-17.2065, 1.1723, None),  # 5
        (30.3666, 1.2995, 1.804),
        (16.8734, 3.5915, 1.54814),
        (-16.1815, 1.0, None),
        (INF, d9, None),
        (-177.7449, 2.5999, 1.52542),  # 10
        (203.1547, 0.3492, None),
        (48.5, 1.9752, 1.5927),
        (284.6343, 4.9357, None),
        (-10.6981, 1.7867, 1.734),
        (-50.6583, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6608970B1/lens-table-2")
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
