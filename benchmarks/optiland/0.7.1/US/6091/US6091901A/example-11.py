"""Zoom lens, 8 elements, 31.31 to 147.46 mm, f/4.6 to 13.15. Optiland 0.7.1.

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
    1: (1.75, 2.64, 16.28, 5.993577),
    2: (31.02, 16.43, 2.49, 65.19074),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (425.74, -0.00016791, -2.1453e-06, 3.9244e-08, -2.129e-09),
    14: (0.0, 1.6394e-05, -7.0685e-08, -1.7003e-10, -6.6592e-11),
    15: (-0.64311, 3.5297e-05, 4.1903e-08, 9.7848e-10, -1.2938e-11),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (391.436, 1.2, 1.77122),  # 1
        (30.31, 0.58, None),
        (31.878, 2.69, 1.60945),
        (-92.398, d4, None),
        (-73.239, 1.0, 1.8664),  # 5
        (34.478, 1.92, 1.847),
        (-2091.672, 0.2, None),
        (18.191, 1.98, 1.75212),
        (71.771, 0.69, None),
        (INF, d10, None),  # 10
        (-168.167, 1.0, 1.8205),
        (20.635, 0.95, None),
        (34.845, 7.76, 1.49083),
        (-9.413, d14, None),
        (-11.047, 1.75, 1.70604),  # 15
        (-92.391, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091901A/example-11")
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
