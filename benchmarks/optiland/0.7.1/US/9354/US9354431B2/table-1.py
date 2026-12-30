"""Zoom lens, 8 elements, 3.12 to 8.96 mm, f/1.46 to 2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.16  # no value depends on it

POSITIONS = {  # d6, d7, d16
    1: (10.85, 7.62492, 5.3),
    2: (1.70997, 0.757, 12.16701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.000264394, -3.00424e-06, 1.53817e-07, -9.74013e-09),
    9: (0.0, 0.000459607, -2.83414e-06, 1.39784e-07, -7.99712e-09),
    15: (0.0, -4.95779e-05, -3.54637e-05, -1.30151e-06, -1.54358e-07),
    16: (0.0, 0.000167274, -2.40486e-05, -2.41311e-06, 1.35554e-09),
}  # fmt: skip


def rows(d6, d7, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (24.7127, 0.87384, 1.740999),  # 1
        (7.0844, 4.94307, None),
        (-34.6623, 0.71, 1.740999),
        (9.6216, 1.085, None),
        (11.3517, 2.48716, 1.808095),  # 5
        (44.6049, d6, None),
        (INF, d7, None),
        (6.9504, 3.98523, 1.496999),
        (-14.9686, 0.11, None),
        (11.7008, 1.75555, 1.729157),  # 10
        (41.0622, 0.71, 1.84666),
        (7.9522, 1.08423, None),
        (11.7204, 1.91508, 1.903664),
        (7.6823, 0.96566, None),
        (10.0989, 2.35275, 1.66955),  # 15
        (-39.4596, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9354431B2/table-1")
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
