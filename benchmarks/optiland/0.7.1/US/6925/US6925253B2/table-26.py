"""Zoom lens for a digital still camera, 5.299-15.931 mm, f/2.72-4.8, table 26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d14, d17, d19
    1: (19.243, 3.898, 1.0, 2.519825),
    2: (7.539, 8.712, 1.0, 2.519938),
    3: (0.8, 17.046, 1.0, 2.519624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.349956, -2.06432e-05, -2.74808e-06, 1.3043e-07, -3.07567e-09),
    8: (-0.139879, -0.000132646, 4.01355e-06, -6.81505e-07, 3.01305e-08),
    13: (0.0, -0.000291528, -9.51726e-06, -8.38223e-07, 4.94365e-08),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.701, 1.2, 1.66549),  # 1
        (6.435, 2.415, None),
        (432.478, 1.15, 1.755),
        (19.593, 2.643, None),
        (15.29, 2.146, 1.74077),  # 5
        (51.063, d6, None),
        (INF, 1.5, None),
        (7.968, 2.2, 1.66549),
        (INF, 0.729, None),
        (10.478, 2.2, 1.6968),  # 10
        (50.596, 0.98, 1.80518),
        (5.509, 0.972, None),
        (22.296, 2.0, 1.60602),
        (-66.133, d14, None),
        (24.264, 0.6, 1.69895),  # 15
        (12.584, 1.9, 1.6968),
        (-53.311, d17, None),
        (INF, 2.22, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6925253B2/table-26")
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
