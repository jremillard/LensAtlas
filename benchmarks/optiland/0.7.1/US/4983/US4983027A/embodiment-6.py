"""Zoom lens, 12 elements, 36.2 to 100 mm, f/4.5 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20, d22
    1: (2.0, 13.047, 1.5, 4.463686),
    2: (7.973, 7.441, 16.105, 4.461616),
    3: (15.882, 2.511, 34.536, 4.45619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00025901, 1.3633e-06, -1.4519e-07, -8.3209e-11, 3.0009e-12),
    16: (0.0, 7.518e-05, 4.0478e-07, -1.267e-08, 1.8149e-10, -9.2009e-13),
}  # fmt: skip


def rows(d5, d15, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (47.643, 1.5, 1.84666),  # 1
        (27.405, 2.7, 1.5168),
        (107.344, 0.15, None),
        (18.089, 2.8, 1.5168),
        (48.311, d5, None),  # 5
        (-54.43, 1.1, 1.7725),
        (10.997, 0.423, None),
        (11.229, 1.8, 1.84666),
        (31.493, 3.0, None),
        (56.22, 1.6, 1.4914),  # 10
        (-28.453, 1.41, None),
        (-30.244, 1.0, 1.80518),
        (26.312, 0.243, None),
        (23.561, 3.7, 1.671),
        (-11.582, d15, None),  # 15
        (-20.04, 2.5, 1.4914),
        (-17.273, 1.95, None),
        (-12.516, 1.5, 1.7545),
        (76.205, 2.5, 1.84666),
        (-195.079, d20, None),  # 20
        (-309.388, 2.0, 1.5168),
        (-772.588, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983027A/embodiment-6")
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
