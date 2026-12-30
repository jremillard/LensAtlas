"""Zoom lens, 9 elements, 1 to 12.17 mm, f/1.85 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d21
    1: (0.17, 4.64, 2.15, 0.947228),
    2: (3.34, 0.63, 1.22, 2.726264),
    3: (4.7, 0.25, 1.91, 1.060407),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.1333, -0.007818, -0.0003252, -0.0002543, 0.000155),
    16: (1.076e-07, 9.692e-05, 4.234e-06, 3.408e-05, -6.216e-05),
}  # fmt: skip


def rows(d6, d12, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (29.022, 0.258, 1.84666),  # 1
        (6.247, 0.244, None),
        (9.486, 0.778, 1.72),
        (-28.725, 0.045, None),
        (4.78, 0.813, 1.72),  # 5
        (58.542, d6, None),
        (8.186, 0.172, 1.7725),
        (1.531, 0.655, None),
        (-3.51, 0.151, 1.72),
        (1.875, 0.215, None),  # 10
        (2.366, 0.517, 1.84666),
        (11.903, d12, None),
        (INF, 0.323, None),
        (5.38, 0.754, 1.58313),
        (-4.924, d15, None),  # 15
        (3.057, 0.172, 1.84666),
        (1.652, 0.043, None),
        (1.708, 0.819, 1.48749),
        (-3.154, 1.078, None),
        (INF, 1.078, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5739961A/example-24")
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
