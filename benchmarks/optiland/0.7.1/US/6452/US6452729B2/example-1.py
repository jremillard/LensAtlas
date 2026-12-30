"""Zoom lens for a digital camera, 8 elements, 4.45 to 12.7 mm, f/2.58 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d15, d17, d19
    1: (12.312, 1.233, 2.066, 1.1987),
    2: (5.0, 5.941, 1.344, 1.197),
    3: (1.0, 11.857, 0.7, 1.1935),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00064512, -2.7859e-05, 4.5026e-07),
    4: (0.0, 8.035e-05, -3.5506e-05, 3.3543e-07),
    15: (0.0, 0.0015384, 3.312e-05, 8.4739e-07),
    16: (0.0, -0.00055664, -1.9026e-05, 1.6174e-06),
    17: (0.0, 0.00015165, -2.3729e-05, 1.3818e-06),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (19.698, 0.8, 1.54072),  # 1
        (5.198, 3.187, None),
        (-29.535, 0.8, 1.522),
        (8.903, 1.149, None),
        (13.334, 1.5, 1.84666),  # 5
        (97.326, d6, None),
        (INF, 0.6, None),
        (9.366, 1.705, 1.7545),
        (40.867, 0.1, None),
        (6.624, 2.251, 1.7545),  # 10
        (39.738, 0.448, None),
        (-1936.446, 0.8, 1.84666),
        (4.801, 0.783, None),
        (5.654, 2.567, 1.522),
        (76.172, d15, None),  # 15
        (-50.0, 3.0, 1.7545),
        (-10.441, d17, None),
        (INF, 2.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452729B2/example-1")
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
