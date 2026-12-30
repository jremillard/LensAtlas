"""Zoom lens, 7 elements, 5.964 to 17.393 mm, f/2.8 to 5.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (15.529, 4.857, 3.341, 1.129545),
    2: (7.298, 11.061, 2.565, 1.109536),
    3: (1.65, 20.065, 2.314, 1.073024),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.742687, 1.45088e-05, 1.70813e-06, -6.25193e-08, 7.91262e-10),
    6: (-0.604891, -8.66906e-06, 1.37873e-06, -8.55598e-08, 8.5368e-10),
    13: (0.682611, -0.000127919, 8.92286e-06, -4.14031e-07, 7.67921e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (61.136, 1.5, 1.75016),  # 1
        (5.435, 2.63, None),
        (10.744, 1.73, 1.84666),
        (24.549, d4, None),
        (INF, 0.9, None),  # 5
        (7.89, 1.68, 1.80431),
        (42.884, 1.076, None),
        (9.227, 1.4, 1.7725),
        (-78.853, 0.6, 1.84666),
        (5.313, 0.635, None),  # 10
        (76.126, 1.2, 1.834),
        (-23.315, d12, None),
        (15.967, 1.8, 1.66556),
        (-104.75, d14, None),
        (INF, 2.1, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7023623B2/table-10")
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
