"""Projection zoom lens, 11 elements, 1 to 1.8 mm, f/1.7 to 2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.781, 1.829, 0.175, 0.028, -5.38404e-05),
    2: (0.908, 1.386, 0.839, 0.674, 7.74242e-05),
    3: (0.639, 0.895, 1.183, 1.086, 0.002595004),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-78.7326, 0.087886, -0.031583, 0.0097073, -0.0010453),
    2: (-81.0, 0.098226, -0.05384, 0.016119, -0.0028771),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (107.04, 0.246, 1.491),  # 1
        (6.929, 0.633, None),
        (-3.867, 0.088, 1.6968),
        (1.755, d4, None),
        (-290.004, 0.265, 1.834),  # 5
        (-5.173, 0.006, None),
        (2.545, 0.232, 1.7995),
        (10.535, d8, None),
        (2.226, 0.224, 1.5638),
        (-15.478, d10, None),  # 10
        (-3.5, 0.059, 1.8052),
        (1.952, 0.064, None),
        (73.606, 0.159, 1.6516),
        (-1.865, 0.07, None),
        (-1.041, 0.088, 1.8052),  # 15
        (2.902, 0.442, 1.64),
        (-1.54, 0.082, None),
        (9.358, 0.292, 1.8467),
        (-2.88, d19, None),
        (4.462, 0.291, 1.5638),  # 20
        (-4.427, 0.713, None),
        (INF, 1.539, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-13")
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
