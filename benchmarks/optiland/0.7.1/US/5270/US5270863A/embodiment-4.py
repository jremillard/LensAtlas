"""Zoom lens, 5 elements, 10 to 17 mm, f/4.4 to 7.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d8, d10, d12
    1: (8.474, 1.41, 9.267, 1.157707),
    2: (5.097, 3.573, 10.481, 1.156827),
    3: (1.794, 3.154, 14.232, 1.155373),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.00026966, 7.3706e-06, 8.6099e-08),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (202.6193, 1.0, 1.6968),  # 1
        (9.4339, 8.1336, None),
        (INF, d3, None),
        (25.2296, 2.6, 1.717),
        (-16.0963, 0.2, None),  # 5
        (9.1424, 4.5103, 1.56732),
        (-13.9626, 2.3442, 1.84666),
        (8.7361, d8, None),
        (57.3327, 1.9, 1.51633),
        (-26.34, d10, None),  # 10
        (INF, 0.6, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270863A/embodiment-4")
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
