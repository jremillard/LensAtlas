"""Video lens, 7 elements, 9 to 18 mm, f/2 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d15
    1: (16.902, 12.89388),
    2: (8.116, 16.00062),
    3: (1.902, 20.39461),
}

ASPHERES = {  # surface: K, A4
    4: (-0.49257, -1.1008e-05),
    6: (-28.0908, 1.3418e-07),
    10: (0.013904, -1.4912e-05),
    13: (0.03031, 6.0161e-05),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.586, 1.2, 1.834),  # 1
        (8.356, 3.56, None),
        (-61.69, 1.7, 1.491),
        (12.183, 0.84, None),
        (12.706, 2.5, 1.585),  # 5
        (97.396, d6, None),
        (INF, 1.5, None),
        (111.295, 2.1, 1.7725),
        (-28.67, 0.2, None),
        (8.34, 4.8, 1.491),  # 10
        (-30.709, 0.55, None),
        (-17.654, 2.36, 1.585),
        (7.352, 1.31, None),
        (16.555, 2.7, 1.48749),
        (-14.369, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5054897A/embodiment-1")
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
