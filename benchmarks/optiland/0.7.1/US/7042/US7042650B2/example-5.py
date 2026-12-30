"""Zoom lens, 6 elements, 5.8 to 22.1 mm, f/2.95 to 4.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d2, d7, d9, d13, d15
    1: (23.49, 7.205, 1.0, 2.286, 1.035794),
    2: (3.594, 6.196, 15.349, 1.182, 1.029485),
    3: (0.8, 6.784, 22.085, 1.122, 1.031611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00033304, 1.5726e-05, -2.1793e-07, 1.0196e-09),
    2: (0.0, -0.00060051, 1.0239e-05, 2.363e-07, -6.3119e-09),
    6: (0.0, -0.00090055, 7.7029e-05, -6.4898e-06, 2.9702e-07),
    7: (0.0, -0.00049704, 0.00010218, -8.958e-06, 3.082e-07),
    13: (0.0, 0.00040975, 1.5831e-05, -1.7176e-06, 5.8797e-08),
}  # fmt: skip


def rows(d2, d7, d9, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-22.547, 1.2, 1.4931),  # 1
        (9.725, d2, None),
        (9.159, 2.432, 1.76665),
        (-30.086, 1.0, None),
        (INF, 1.0, None),  # 5
        (-24.422, 0.8, 1.84666),
        (18.027, d7, None),
        (25.785, 2.331, 1.75834),
        (-22.433, d9, None),
        (11.255, 0.8, 1.75834),  # 10
        (5.259, 0.307, None),
        (5.644, 3.649, 1.5251),
        (64.108, d13, None),
        (INF, 2.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042650B2/example-5")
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
