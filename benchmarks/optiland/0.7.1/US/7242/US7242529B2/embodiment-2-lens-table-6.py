"""Zoom lens, 10 elements, 6.49 to 18.49 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d10, d13, d20, d26
    1: (0.5, 12.24, 5.49, 3.22, 0.561995),
    2: (6.16, 6.58, 3.76, 4.95, 0.561095),
    3: (11.04, 1.7, 1.88, 6.83, 0.53603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-0.028742, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 0.0020015, 8.0313e-05, -2.1351e-06, 1.8651e-07),
    21: (6.9717, -0.00038668, 0.00011494, 1.0948e-06, -2.6828e-07),
    22: (0.7941, 0.00030321, 9.8154e-05, -1.5922e-06, -7.0176e-08),
}  # fmt: skip


def rows(d7, d10, d13, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (41.221, 0.6, 1.84666),  # 1
        (9.706, 2.37, None),
        (INF, 4.82, 1.90366),
        (INF, 4.82, 1.90366),
        (INF, 0.2, None),  # 5
        (22.077, 1.86, 1.7725),
        (-22.077, d7, None),
        (-20.437, 0.5, 1.7432),
        (6.493, 1.32, 1.84666),
        (13.734, d10, None),  # 10
        (INF, 0.85, None),
        (11.316, 0.98, 1.58913),
        (24.118, d13, None),
        (10.005, 2.01, 1.70154),
        (-89.484, 0.2, None),  # 15
        (7.603, 2.81, 1.48749),
        (-12.596, 0.5, 1.84666),
        (8.576, 0.6, None),
        (7.464, 3.24, 1.5247),
        (5.808, d20, None),  # 20
        (-10.214, 2.18, 1.5247),
        (-5.77, 0.2, None),
        (INF, 1.48, 1.51633),
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7242529B2/embodiment-2-lens-table-6")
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
