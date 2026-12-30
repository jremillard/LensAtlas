"""Zoom lens, 8 elements, 28.02 to 131.94 mm, f/4.6 to 13.15. Optiland 0.7.1.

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
    1: (1.75, 3.0, 13.39, 5.9958),
    2: (24.64, 12.14, 2.0, 66.796592),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (14.396, -0.00014263, -1.878e-06, 6.5434e-08, -2.4923e-09),
    14: (0.0, 7.4931e-05, 4.422e-07, -8.3272e-09, 3.0566e-10),
    16: (0.0, -7.5242e-05, 2.4318e-07, -7.364e-10, 7.0852e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-94.083, 1.2, 1.64873),  # 1
        (18.077, 0.62, None),
        (19.019, 4.68, 1.65266),
        (-66.921, d4, None),
        (-113.809, 1.0, 1.881),  # 5
        (28.739, 1.82, 1.847),
        (278.504, 0.8, None),
        (15.358, 2.14, 1.59856),
        (148.984, 0.58, None),
        (INF, d10, None),  # 10
        (-34.46, 1.0, 1.8498),
        (57.762, 1.93, None),
        (49.572, 5.0, 1.48762),
        (-9.012, d14, None),
        (-12.763, 1.75, 1.697),  # 15
        (89.781, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091901A/example-4")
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
