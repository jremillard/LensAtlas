"""Zoom lens, 10 elements, 1 to 9.1 mm, f/1.85 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d20
    1: (0.145, 3.026, 0.984, 1.126, 0.58792),
    2: (2.199, 0.973, 0.257, 1.853, 0.58674),
    3: (3.026, 0.145, 1.085, 1.026, 0.59249),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-1.082736, 0.0123738, 0.00175719, 0.000361262),
    17: (0.220865, -0.0410063, -0.00991149, 0.00374162),
}  # fmt: skip


def rows(d5, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (9.8578, 0.145, 1.92286),  # 1
        (3.9941, 0.536, 1.755),
        (104.0376, 0.036, None),
        (4.091, 0.411, 1.883),
        (15.0472, d5, None),  # 5
        (15.0472, 0.073, 1.883),
        (1.4333, 0.315, None),
        (-1.4974, 0.073, 1.835),
        (1.8748, 0.304, 1.92286),
        (-5.5186, d10, None),  # 10
        (INF, 0.364, None),
        (1.6731, 1.273, 1.8061),
        (INF, 0.158, 1.84666),
        (1.4057, 0.091, None),
        (1.9999, 0.34, 1.497),  # 15
        (-10.1546, d16, None),
        (1.7656, 0.551, 1.48749),
        (-5.3089, d18, None),
        (INF, 0.373, 1.55671),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7199941B2/table-5")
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
