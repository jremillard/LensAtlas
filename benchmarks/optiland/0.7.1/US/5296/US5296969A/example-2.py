"""Zoom lens, 12 elements, 6.7 to 50.44 mm, f/1.85 to 2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d22
    1: (0.9, 16.837, 5.499, 4.379, 1.169344),
    2: (9.913, 7.824, 3.288, 6.59, 1.169523),
    3: (16.437, 1.3, 8.378, 1.5, 1.168805),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.1946, -0.00032421, -4.2221e-06, -3.3795e-09, -2.12e-09),
    16: (-0.0176, -0.00012306, -2.5845e-06, -7.5632e-08, 5.2398e-09),
}  # fmt: skip


def rows(d5, d10, d15, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (31.49, 1.0, 1.84666),  # 1
        (19.7362, 4.4, 1.56873),
        (4430.218, 0.15, None),
        (22.7257, 3.0, 1.60311),
        (116.7742, d5, None),  # 5
        (115.6858, 0.7, 1.7725),
        (7.0383, 2.75, None),
        (-9.5163, 0.7, 1.48749),
        (10.6247, 1.95, 1.84666),
        (68.0601, d10, None),  # 10
        (INF, 1.3, None),
        (6.4442, 5.0467, 1.58913),
        (-33.9443, 0.15, None),
        (13.6111, 0.7, 1.84666),
        (5.6389, d15, None),  # 15
        (9.1983, 2.6, 1.58913),
        (-109.4641, d17, None),
        (INF, 1.6, 1.51633),
        (INF, 4.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.6, 1.48749),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296969A/example-2")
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
