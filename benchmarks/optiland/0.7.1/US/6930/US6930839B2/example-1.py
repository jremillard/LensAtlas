"""Zoom lens, 6 elements, 6 to 17.3 mm, f/2.95 to 4.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d2, d9, d15
    1: (21.597, 1.0, 1.001323),
    2: (5.154, 10.165, 1.001213),
    3: (2.607, 14.254, 1.000524),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00037244, 1.5081e-05, -1.8789e-07, 6.5368e-10),
    2: (0.0, -0.00071541, 7.663e-06, 4.1941e-07, -1.0107e-08),
    5: (0.0, 0.00033144, 4.7309e-05, -1.0852e-05, 6.7862e-07),
    6: (0.0, 0.00071541, 6.4576e-05, -1.2229e-05, 7.4861e-07),
    13: (0.0, 0.0011793, 9.6628e-06, 3.2872e-07, 4.5109e-10),
}  # fmt: skip


def rows(d2, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-24.0, 1.2, 1.5251),  # 1
        (8.537, d2, None),
        (8.946, 2.62, 1.7545),
        (-28.455, 1.88, None),
        (-14.577, 0.8, 1.84666),  # 5
        (155.719, 0.8, None),
        (INF, 7.471, None),
        (21.53, 1.721, 1.7926),
        (-31.317, d9, None),
        (65.851, 0.8, 1.7985),  # 10
        (6.992, 0.1, None),
        (6.038, 2.772, 1.5251),
        (-37.83, 2.24, None),
        (INF, 2.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6930839B2/example-1")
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
