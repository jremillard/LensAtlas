"""Zoom lens, 15 elements, 24.8 to 78 mm, f/4.6 to 7.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15, d24, d29
    1: (0.98, 7.172, 14.898, 9.871941),
    2: (8.46, 4.527, 6.006, 36.604347),
    3: (18.0, 0.353, 0.738, 74.05517),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.3861e-07, -1.434e-09, -1.872e-12, -1.0144e-14),
    14: (0.0, 3.3955e-06, 1.0323e-08, -1.4099e-09, 1.1055e-11),
    27: (0.0, 6.395e-06, -3.989e-08, 2.6623e-10, -7.1277e-13),
}  # fmt: skip


def rows(d6, d15, d24, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (83.696, 1.85, 1.834),  # 1
        (24.97, 7.627, None),
        (7327.97, 4.452, 1.5927),
        (-81.98, 14.033, None),
        (72.0, 5.85, 1.603),  # 5
        (-42.852, d6, None),
        (-29.2728, 1.45, 1.83481),
        (18.566, 0.5394, None),
        (21.865, 4.25, 1.80518),
        (-88.367, 0.946, None),  # 10
        (-76.878, 1.7, 1.83481),
        (559.785, 3.3558, None),
        (47.763, 2.2, 1.65128),
        (-38.0844, 0.363, None),
        (INF, d15, None),  # 15
        (-70.046, 1.25, 1.834),
        (23.879, 4.85, 1.50743),
        (-20.675, 0.1, None),
        (-1305.79, 3.25, 1.81554),
        (-25.372, 0.9606, None),  # 20
        (-17.123, 1.25, 1.7847),
        (-127.063, 0.1, None),
        (205.755, 5.5, 1.603),
        (-20.936, d24, None),
        (-66.813, 4.15, 1.84666),  # 25
        (-25.619, 1.8096, None),
        (-21.4414, 1.85, 1.81554),
        (23.573, 3.25, 1.80207),
        (45.16, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5172273A/embodiment-3")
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
