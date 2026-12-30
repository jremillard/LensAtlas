"""Video zoom lens, 11 elements, 3.52 to 63.48 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.53, 22.73, 6.88, 1.0, 5.233),
    2: (21.93, 1.33, 4.6, 3.28, 5.233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.4394296, -0.0001035117, -2.24568e-07, 3.902233e-09, 1.93347e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (58.303, 0.95, 1.92516),  # 1
        (28.319, 5.48, 1.69807),
        (-386.331, 0.11, None),
        (27.662, 3.56, 1.83763),
        (80.527, d5, None),  # 5
        (109.004, 0.66, 1.82409),
        (7.666, 2.9, None),
        (-10.751, 0.64, 1.74966),
        (6.311, 2.9, 1.80786),
        (116.125, d10, None),  # 10
        (INF, 1.38, None),
        (22.4638, 2.76, 1.61418),
        (-12.497, 0.41, None),
        (-12.037, 0.95, 1.86662),
        (-18.142, d15, None),  # 15
        (18.903, 2.39, 1.60011),
        (-30.493, d17, None),
        (17.019, 0.85, 1.82102),
        (6.783, 0.64, None),
        (12.903, 2.1, 1.484),  # 20
        (-12.903, 1.0, None),
        (INF, 3.7, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5694252A/example-1")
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
out["focal_length_wide"] = focal_length(lens)
print(json.dumps(out))
