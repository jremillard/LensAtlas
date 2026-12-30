"""Zoom lens, 8 elements, 31.31 to 147.28 mm, f/4.6 to 13.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 2.62, 16.08, 5.990585),
    2: (30.96, 16.57, 2.0, 61.80599),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (107.49, -0.00015103, -2.2208e-06, 5.6034e-08, -2.0053e-09),
    14: (0.0, 2.0344e-05, 2.7207e-08, -3.6543e-09, 2.6537e-11),
    15: (-0.64042, 3.8297e-05, 4.8352e-09, 7.6473e-10, -1.1378e-11),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (305.194, 1.2, 1.76503),  # 1
        (25.783, 0.59, None),
        (26.97, 2.82, 1.63935),
        (-110.82, d4, None),
        (-53.0, 1.0, 1.87482),  # 5
        (32.088, 1.97, 1.847),
        (-224.126, 0.2, None),
        (19.294, 2.1, 1.70277),
        (308.623, 0.55, None),
        (INF, d10, None),  # 10
        (-131.454, 1.0, 1.84925),
        (25.106, 1.53, None),
        (48.293, 7.0, 1.49202),
        (-9.712, d14, None),
        (-10.519, 1.75, 1.73257),  # 15
        (-68.36, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091901A/example-9")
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
