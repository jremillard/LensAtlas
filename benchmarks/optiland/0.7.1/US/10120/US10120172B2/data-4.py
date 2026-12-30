"""Camera lens, 10 elements, 35.14 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d15
    1: (2.85, 15.75),
    2: (16.19, 2.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.48394e-05, -2.45021e-08, -8.0903e-12),
    10: (0.0, 1.43684e-05, -1.0178e-08, 0.0),
}  # fmt: skip


def rows(d11, d15):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (25.024, 3.34, 1.85478),  # 1
        (215.666, 0.9, 1.53775),
        (9.448, 8.38, None),
        (-93.499, 1.81, 1.7725),
        (-32.555, 4.15, None),  # 5
        (-16.325, 0.81, 1.85478),
        (44.167, 4.59, 1.62299),
        (-21.723, 0.15, None),
        (65.204, 4.76, 1.76802),
        (-17.392, 0.5, None),  # 10
        (INF, d11, None),
        (-171.676, 1.37, 1.95906),
        (-45.565, 0.5, 1.7495),
        (21.599, 5.87, None),
        (INF, d15, None),  # 15
        (68.834, 1.0, 1.72916),
        (30.368, 7.59, 1.58913),
        (-35.497, 34.2, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10120172B2/data-4")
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
print(json.dumps(out))
