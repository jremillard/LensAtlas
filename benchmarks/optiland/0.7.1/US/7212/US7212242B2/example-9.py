"""Zoom lens, 4 elements, 4.38 to 8.45 mm, f/2.84 to 3.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9
    1: (6.59, 2.77),
    2: (3.46, 4.13),
    3: (1.42, 5.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00317076, -0.000137514, 1.96035e-06),
    2: (0.0, 0.00308247, 0.000363679, -3.34382e-05),
    3: (0.0, -0.00189408, 0.000205447, -6.40061e-06),
    4: (0.0, -0.00203988, 0.000130917, -2.56924e-06),
    6: (0.0, -0.00161253, -7.47302e-05, -2.30842e-05),
    7: (0.0, 0.00313913, -0.00153242, 0.000198597),
    8: (0.0, -0.0143433, -0.00219219, 6.46815e-05),
    9: (0.0, -0.0154578, -0.00119883, 0.000238275),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (72.039, 1.2, 1.883),  # 1
        (4.217, 1.62, None),
        (5.885, 1.27, 1.84666),
        (9.267, d4, None),
        (INF, 0.8, None),  # 5
        (3.053, 3.93, 1.497),
        (-6.282, 0.0, None),
        (6.618, 0.8, 1.84666),
        (3.348, d9, None),
        (INF, 1.44, 1.54771),  # 10
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),
        (INF, 1.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212242B2/example-9")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
