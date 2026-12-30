"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.21 to 1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16
    1: (29.598, 1.4, 5.2, 5.0, 13.777045),
    2: (14.206, 16.791, 2.479, 7.721, 13.777859),
    3: (2.0, 28.998, 5.105, 5.095, 13.777785),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00010906, -1.4505e-07, -1.8237e-08),
    11: (0.0, 3.976e-05, 4.499e-08, 6.7384e-10),
    14: (0.0, 4.7188e-06, 1.3754e-08, -2.244e-10),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (29.872, 1.5, 1.84666),  # 1
        (20.258, 1.4, None),
        (21.604, 5.1, 1.713),
        (540.678, d4, None),
        (-91.246, 1.2, 1.7725),  # 5
        (8.453, 3.7, None),
        (65.493, 1.9, 1.84666),
        (-107.862, d8, None),
        (INF, d9, None),
        (72.053, 3.0, 1.713),  # 10
        (-37.462, 7.5, None),
        (109.869, 1.3, 1.84666),
        (19.982, 5.4, 1.618),
        (-17.991, d14, None),
        (INF, 5.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-8")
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
