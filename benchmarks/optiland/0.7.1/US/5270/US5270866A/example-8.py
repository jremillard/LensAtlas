"""Zoom lens, 8 elements, 36.5 to 97.3 mm, f/3.4 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (16.07, 13.11, 10.67198),
    2: (1.05, 8.37, 31.838),
    3: (0.69, 2.45, 58.21378),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    3: (0.0, 3.063e-05, -7.446e-06, -2.976e-08, 7.224e-11, -3.603e-13),
    16: (0.0, -0.03597, -6.077e-05, -7.158e-08, -8.399e-10, -5.079e-12),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-88.79, 1.95, 1.72),  # 1
        (27.82, 0.58, None),
        (21.34, 3.58, 1.68893),
        (45.98, d4, None),
        (33.1, 3.36, 1.57135),  # 5
        (-59.4, 0.59, None),
        (16.68, 3.06, 1.57135),
        (98.52, 0.72, None),
        (-53.22, 4.33, 1.84666),
        (19.17, 0.72, None),  # 10
        (41.1, 3.69, 1.68893),
        (-27.53, 1.59, None),
        (INF, d13, None),
        (-34.08, 3.96, 1.68893),
        (-15.52, 2.75, None),  # 15
        (-58.6, 1.69, 1.66672),
        (-94.33, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270866A/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
