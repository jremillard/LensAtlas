"""Zoom lens, 11 elements, 4.8 to 15.5 mm, f/2.83 to 3.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d8, d17, d21, d23
    1: (2.43, 11.584, 1.18, 1.609, 1.197373),
    2: (5.01, 3.183, 7.784, 0.825, 1.195097),
    3: (4.866, 1.0, 13.237, 0.7, 0.331597),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.8378e-05, 9.1459e-06, -1.7059e-07),
    4: (0.0, -0.00030623, 7.7956e-06, -2.6508e-07),
    17: (0.0, 0.0015313, 4.836e-05, 3.3469e-06),
    18: (0.0, 0.0033814, -0.00012472, 4.5839e-06),
    19: (0.0, 0.0039759, -0.0001237, 4.7201e-06),
}  # fmt: skip


def rows(d4, d8, d17, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (11.104, 0.8, 1.7433),  # 1
        (6.378, 2.3, None),
        (14.802, 1.8, 1.522),
        (20.396, d4, None),
        (-20.0, 0.8, 1.63854),  # 5
        (9.907, 0.8, None),
        (10.952, 1.5, 1.84666),
        (27.854, d8, None),
        (INF, 0.6, None),
        (16.003, 1.787, 1.7725),  # 10
        (-34.803, 0.1, None),
        (6.218, 2.784, 1.7545),
        (-93.239, 0.01, 1.514),
        (-93.241, 0.7, 1.84666),
        (5.71, 1.002, None),  # 15
        (11.201, 1.5, 1.522),
        (16.808, d17, None),
        (-50.0, 1.0, 1.5834),
        (-55.066, 0.515, None),
        (37.772, 1.5, 1.7859),  # 20
        (-20.359, d21, None),
        (INF, 2.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721106B2/example-5")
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
