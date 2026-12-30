"""Zoom lens, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d11, d17, d22, d29
    1: (1.13, 0.19, 3.85, 2.3, 1.729729),
    2: (1.13, 2.69, 1.35, 1.39, 2.641717),
    3: (1.13, 3.76, 0.28, 2.92, 1.107926),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-1.06095, 0.000672813, -0.00170127, 0.00273867, -0.000707303),
}  # fmt: skip


def rows(d2, d11, d17, d22, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (7.2491, 0.3011, 1.60311),  # 1
        (4.8359, d2, None),
        (INF, 0.2125, 1.523),
        (INF, 0.5845, 1.4165),
        (INF, 0.2125, 1.523),  # 5
        (INF, 0.1417, None),
        (7.9937, 0.2125, 1.84666),
        (3.9434, 0.7261, 1.60311),
        (-189.8373, 0.0354, None),
        (4.2844, 0.5756, 1.7725),  # 10
        (51.2942, d11, None),
        (4.0459, 0.1063, 1.883),
        (1.1525, 0.4343, None),
        (-1.5931, 0.1063, 1.6968),
        (2.7898, 0.1594, None),  # 15
        (3.237, 0.2834, 1.84666),
        (-8.9972, d17, None),
        (INF, 0.21, None),
        (4.87464, 0.673, 1.58313),
        (-2.7974, 0.0705, None),  # 20
        (-2.2248, 0.1594, 1.7725),
        (-3.5587, d22, None),
        (7.6081, 0.124, 1.84666),
        (2.2485, 0.549, 1.51742),
        (-7.2195, 0.0354, None),  # 25
        (4.3184, 0.4073, 1.51633),
        (-5.8237, 0.8855, None),
        (INF, 0.8855, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677792A/embodiment-1")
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
