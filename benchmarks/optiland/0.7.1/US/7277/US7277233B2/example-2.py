"""Zoom lens, 6 elements, 8.16 to 23.519 mm, f/2.78 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (18.95, 8.51, 3.93),
    2: (8.79, 12.48, 4.69),
    3: (2.56, 24.73, 3.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.639, -2.98759e-05, 3.27427e-06, -1.20087e-07, 1.35884e-09),
    6: (0.0, -0.00025003, -5.47642e-06, -2.7567e-07, 7.44525e-10),
    7: (0.0, 1.00025e-05, -4.4699e-06, -2.98489e-07, 5.19077e-09),
    12: (0.0, 9.29735e-05, -3.43799e-06, 5.61229e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (486.879, 1.2, 1.7433),  # 1
        (6.572, 1.84, None),
        (11.096, 2.64, 1.90366),
        (29.983, d4, None),
        (INF, 0.2, None),  # 5
        (9.565, 2.4, 1.58313),
        (-32.947, 0.1, None),
        (10.752, 2.31, 1.7725),
        (-10.752, 0.7, 1.64769),
        (5.145, d10, None),  # 10
        (15.888, 1.74, 1.58313),
        (-92.317, d12, None),
        (INF, 0.86, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 0.43, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7277233B2/example-2")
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
