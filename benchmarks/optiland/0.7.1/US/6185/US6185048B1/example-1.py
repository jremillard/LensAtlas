"""Zoom lens, 7 elements, 5.5 to 15.94 mm, f/2.79 to 4.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13, d15
    1: (0.989, 8.706, 5.958, 2.295, 6.895211),
    2: (4.786, 4.91, 2.921, 4.273, 7.953764),
    3: (8.395, 1.3, 0.936, 4.368, 9.844294),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00060228, -8.2596e-06, -2.9515e-08, -3.1439e-08),
    10: (-0.2184, -0.0009275, -4.4012e-06, -3.1389e-07, -2.1537e-08),
}  # fmt: skip


def rows(d4, d8, d9, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.3312, 1.2, 1.84666),  # 1
        (14.2714, 0.55, None),
        (19.0981, 2.566, 1.6968),
        (-211.9146, d4, None),
        (-99.9978, 0.84, 1.7725),  # 5
        (4.9137, 1.765, None),
        (16.3236, 1.76, 1.80518),
        (99.9991, d8, None),
        (INF, d9, None),
        (4.9282, 2.9, 1.58913),  # 10
        (-21.5942, 0.316, None),
        (8.1812, 0.7, 1.84666),
        (3.9286, d13, None),
        (12.8501, 2.1, 1.6968),
        (-35.275, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6185048B1/example-1")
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
