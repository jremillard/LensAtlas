"""Zoom lens, 6 elements, 5.4 to 10.5 mm, f/3.18 to 4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d15
    1: (8.994, 1.0, 7.985607),
    2: (4.674, 3.314, 7.984983),
    3: (1.5, 6.62, 7.98374),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0013045, 1.1643e-05, 5.1406e-06),
    12: (0.0, -0.0022747, -3.6716e-06, -3.2887e-06),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (10.456, 2.128, 1.85),  # 1
        (3.87, 2.166, None),
        (16.226, 1.4, 1.5251),
        (6.827, 1.322, None),
        (8.144, 1.514, 1.8335),  # 5
        (13.791, d6, None),
        (INF, 1.5, None),
        (5.95, 1.897, 1.74989),
        (-43.969, 1.242, None),
        (-11.144, 0.753, 1.84714),  # 10
        (10.245, 0.4, None),
        (12.59, 2.297, 1.5251),
        (-6.634, d13, None),
        (INF, 3.4, 1.54426),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6229655B1/example-5")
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
