"""Zoom lens, 9 elements, 35.998 to 101.987 mm, f/2.63 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (26.796, 7.065382),
    2: (10.485, 16.78205),
    3: (0.8, 33.12713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.806579, -1.11456e-05, -5.08768e-08, -1.06122e-10, 1.80469e-13),
    16: (-0.551248, -7.16839e-06, 7.92465e-09, -3.13423e-10, 4.44033e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-75.61, 1.0, 1.835),  # 1
        (36.909, 1.755, None),
        (40.442, 4.041, 1.84666),
        (183.707, d4, None),
        (20.506, 7.045, 1.56138),  # 5
        (-250.205, 0.8, None),
        (24.543, 3.773, 1.5168),
        (-116.994, 0.551, None),
        (-58.118, 1.0, 1.8503),
        (18.648, 8.695, 1.497),  # 10
        (-33.248, 1.0, None),
        (INF, 12.713, None),
        (-56.396, 6.86, 1.7847),
        (-11.814, 1.0, 1.883),
        (-51.477, 4.97, None),  # 15
        (-12.778, 1.0, 1.62041),
        (-39.766, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-23")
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
