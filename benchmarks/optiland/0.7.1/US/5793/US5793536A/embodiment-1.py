"""Zoom lens, 10 elements, 1 to 2.827 mm, f/3.59 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d18, d19
    1: (1.57725, 0.0, 1.58862),
    2: (0.64592, 0.22951, 2.01389),
    3: (0.11482, 0.59928, 2.69835),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.8657, 0.15913, 0.2751, -0.38247, 0.16736),
}  # fmt: skip


def rows(d7, d18, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (2.89, 0.0777, 1.796681),  # 1
        (0.7334, 0.0015, 1.50625),
        (0.6206, 0.4275, None),
        (-8.2489, 0.0729, 1.716999),
        (2.8899, 0.0049, None),  # 5
        (1.4337, 0.1992, 1.79504),
        (28.1762, d7, None),
        (INF, 0.0243, None),
        (1.2946, 0.136, 1.603001),
        (7.4007, 0.0049, None),  # 10
        (1.0102, 0.1457, 1.603001),
        (4.9871, 0.0049, None),
        (0.8152, 0.2089, 1.5168),
        (-2.7374, 0.1117, 1.834),
        (0.6125, 0.0777, None),  # 15
        (1.8649, 0.0583, 1.772789),
        (0.6291, 0.2307, 1.51823),
        (-1.5181, d18, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793536A/embodiment-1")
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
