"""Projection zoom lens, 11 elements, 1 to 1.7 mm, f/1.61 to 2.13. Optiland 0.7.1.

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
    1: (1.502, 1.546, 0.249, 0.024, 0.008345723),
    2: (0.849, 1.078, 0.82, 0.584, 0.001026062),
    3: (0.598, 0.593, 1.166, 0.974, 1.67026e-05),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-76.1023, -0.038294, 0.96886, -1.9929, 1.7476, -0.45848, -0.29598, 0.15546, 0.053358, -0.023632, -0.016434, 0.0047602, 0.0015136),
    2: (-78.3999, 0.20849, 0.11959, -0.0087291, -0.94735, 0.98503, 0.21373, -0.50353, -0.073261, 0.092026, 0.082467, -0.019196, -0.013168),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-4.13, 0.196, 1.491),  # 1
        (-20.393, 0.57, None),
        (-3.414, 0.083, 1.623),
        (1.687, d4, None),
        (16.348, 0.276, 1.8061),  # 5
        (-4.241, 0.011, None),
        (1.892, 0.209, 1.7725),
        (3.502, d8, None),
        (2.125, 0.241, 1.5163),
        (-16.147, d10, None),  # 10
        (-2.567, 0.052, 1.8052),
        (1.981, 0.075, None),
        (INF, 0.163, 1.7725),
        (-1.828, 0.087, None),
        (-0.939, 0.077, 1.7552),  # 15
        (3.265, 0.419, 1.623),
        (-1.362, 0.017, None),
        (10.72, 0.27, 1.8052),
        (-2.737, d19, None),
        (2.853, 0.387, 1.4875),  # 20
        (-3.702, 0.628, None),
        (INF, 1.265, 1.5163),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270092B2/example-16")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
