"""Zoom lens, 8 elements, 25.8 to 97 mm, f/4.6 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (2.5303, 10.2546, 5.416885),
    2: (8.8015, 4.5465, 23.204898),
    3: (12.8311, 1.0518, 56.628942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.4894, 0.0001172, 2.0128e-07, 2.9664e-11, -2.7017e-10),
    12: (1.2151, 0.00014039, 3.6289e-07, 3.8524e-10, 9.0212e-11),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-66.217, 1.2823, 1.84666),  # 1
        (309.0936, 0.2555, None),
        (17.8461, 2.7575, 1.53966),
        (-230.6629, d4, None),
        (-13.5988, 1.2322, 1.69622),  # 5
        (46.1499, 1.5165, 1.78472),
        (-36.5493, 1.0972, None),
        (INF, 1.8987, None),
        (18.7104, 1.3551, 1.78472),
        (9.993, 4.9363, 1.63246),  # 10
        (-16.5143, d11, None),
        (-14.2333, 2.4867, 1.71736),
        (-11.6116, 1.1649, None),
        (-10.4652, 1.2945, 1.65806),
        (72.4324, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6025960A/lens-table-4")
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
