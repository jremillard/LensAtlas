"""Zoom lens, 11 elements, 29.4 to 100 mm, f/4.12 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d15, d20
    1: (1.7, 12.992, 6.012385),
    2: (10.283, 7.292, 20.71848),
    3: (22.758, 2.1, 38.92593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.00051015, -4.0816e-08, -4.5509e-07, 8.2539e-10, 3.575e-11),
    16: (0.0, 0.00010466, 1.4044e-07, 2.1183e-10, -4.3643e-10, 3.258e-12),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (65.641, 1.2, 1.84666),  # 1
        (35.698, 2.7, 1.5168),
        (-316.395, 0.12, None),
        (19.249, 2.3, 1.51823),
        (33.351, d5, None),  # 5
        (-45.214, 1.0, 1.7725),
        (11.186, 0.325, None),
        (11.162, 1.8, 1.8335),
        (25.964, 2.5, None),
        (734.263, 1.3, 1.4914),  # 10
        (-21.011, 1.15, None),
        (-28.986, 1.0, 1.80518),
        (42.703, 0.015, None),
        (27.248, 4.0, 1.6),
        (-8.897, d15, None),  # 15
        (-17.663, 2.0, 1.4914),
        (-11.565, 1.711, None),
        (-9.642, 1.2, 1.7545),
        (55.217, 2.3, 1.84666),
        (-145.145, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983027A/embodiment-13")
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
