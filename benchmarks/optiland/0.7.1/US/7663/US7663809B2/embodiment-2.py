"""Zoom lens, 6 elements, 7.73 to 14.52 mm, f/2.82 to 4.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.58, 5.87, 4.07, 0.904611),
    2: (5.55, 14.05, 2.28, 0.902612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (110.3671, -5.72e-05, 3.94e-06, -7.32e-08, 5.28e-10),
    2: (-1.0, 9.87e-05, 7.64e-06, -1.29e-07, 1.36e-09),
    6: (-1.0, -0.000109, -2.73e-06, -4.05e-08, 0.0),
    7: (-19.2463, 0.000288, 3.43e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (140.333, 1.0, 1.8047),  # 1
        (6.79, 1.93, None),
        (10.808, 1.95, 1.84666),
        (29.593, d4, None),
        (INF, 0.3, None),  # 5
        (6.209, 2.0, 1.58332),
        (-29.153, 0.15, None),
        (15.024, 1.77, 1.883),
        (-6.658, 0.7, 1.68893),
        (4.177, d10, None),  # 10
        (21.804, 2.25, 1.5168),
        (-21.804, d12, None),
        (INF, 0.8, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7663809B2/embodiment-2")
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
print(json.dumps(out))
