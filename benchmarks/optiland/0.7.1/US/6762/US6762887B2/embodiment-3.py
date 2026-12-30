"""Zoom lens, 7 elements, 3.05 to 7.9 mm, f/1.02 to 1.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d7, d15, d17
    1: (10.103, 7.7, 1.0, 4.227183),
    2: (2.587, 4.387, 4.313, 4.2284),
    3: (1.62, 0.651, 8.049, 4.228552),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.595589e-05, -1.817728e-08, 1.016315e-08, 4.301033e-12),
    10: (1.3710183, -0.0003744645, 5.078833e-06, -4.936176e-07, 5.136866e-09),
    11: (-123.0703588, -3.960936e-05, 7.247353e-06, -4.811472e-07, 5.67636e-09),
}  # fmt: skip


def rows(d6, d7, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (17.753, 0.87, 1.83932),  # 1
        (5.946, 4.12, None),
        (-15.309, 0.9, 1.74678),
        (15.308, 0.91, None),
        (15.702, 3.01, 1.85504),  # 5
        (INF, d6, None),
        (INF, d7, None),
        (11.999, 4.85, 1.73234),
        (INF, 0.43, None),
        (12.332, 2.6, 1.57486),  # 10
        (-32.74, 0.15, None),
        (-40.208, 0.81, 1.85504),
        (9.401, 0.54, None),
        (13.259, 3.96, 1.71615),
        (-13.259, d15, None),  # 15
        (INF, 5.0, 1.51825),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6762887B2/embodiment-3")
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
