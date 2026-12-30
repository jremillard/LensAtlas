"""Zoom lens, 7 elements, 6.49 to 18.5 mm, f/3.18 to 5.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d11, d13, d17
    1: (15.67, 6.12, 1.87, 0.41663),
    2: (7.07, 10.49, 2.02, 0.39745),
    3: (2.11, 18.0, 2.21, 0.35486),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00015558, 6.1766e-06, 5.5896e-08, -6.9081e-09, 9.8435e-11, 0.0),
    2: (-0.1353, -0.00062698, -1.1759e-05, 1.702e-07, -4.0576e-08, 1.4775e-09, -1.0608e-10),
    10: (18.16, 0.0011467, 0.00025684, -7.47e-05, 1.0449e-05, 0.0, 0.0),
    11: (-20.0, 0.0015821, 0.00016778, -2.4279e-05, 4.0813e-06, 0.0, 0.0),
    12: (0.0, -0.00044939, 2.8532e-05, -2.2036e-06, 5.9952e-08, -1.2596e-09, 0.0),
    13: (0.0, -0.000276, 2.4253e-05, -1.6409e-06, 3.2566e-08, -6.8583e-10, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-835.437, 1.2, 1.525),  # 1
        (4.701, 1.88, None),
        (7.407, 1.74, 1.699),
        (13.26, d4, None),
        (11.36, 1.18, 1.816),  # 5
        (-56.655, 0.15, None),
        (4.969, 1.45, 1.729),
        (15.453, 0.8, 1.847),
        (4.038, 0.96, None),
        (-16.688, 0.8, 1.525),  # 10
        (-22.467, d11, None),
        (14.131, 1.81, 1.525),
        (-16.407, d13, None),
        (INF, 0.39, 1.549),
        (INF, 0.67, None),  # 15
        (INF, 0.5, 1.516),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477456B2/example-4")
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
