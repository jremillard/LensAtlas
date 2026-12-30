"""Zoom lens, 15 elements, 18.54 to 34.03 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d18, d27
    1: (17.39, 0.67, 6.98, 38.493066),
    2: (5.02, 4.69, 2.96, 48.120821),
    3: (1.02, 6.74, 0.91, 54.674866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.324e-06, -3.105e-09, 6.459e-12, -5.426e-15, 6.147e-18, 0.0),
    27: (0.0, 1.031e-05, -2.779e-08, 8.238e-10, -7.967e-12, 3.954e-14, -7.441e-17),
}  # fmt: skip


def rows(d7, d12, d18, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (68.14, 2.2, 1.7725),  # 1
        (19.62, 14.46, None),
        (-45.24, 2.1, 1.7859),
        (-47.05, 5.33, None),
        (-43.61, 1.2, 1.83481),  # 5
        (94.27, 3.02, 1.84666),
        (-83.2, d7, None),
        (80.78, 1.0, 1.84666),
        (26.44, 4.65, 1.48749),
        (-67.68, 0.15, None),  # 10
        (32.55, 4.45, 1.58267),
        (-65.39, d12, None),
        (INF, 2.35, None),
        (-109.74, 1.34, 1.883),
        (133.12, 2.46, None),  # 15
        (-30.16, 1.25, 1.6968),
        (31.92, 4.49, 1.84666),
        (-143.09, d18, None),
        (32.22, 8.1, 1.72916),
        (-34.94, 0.34, None),  # 20
        (-34.53, 1.2, 1.834),
        (-100.14, 0.2, None),
        (29.45, 1.3, 1.84666),
        (21.44, 2.76, None),
        (82.37, 7.73, 1.6485),  # 25
        (-17.44, 1.6, 1.80518),
        (-59.011, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5710669A/example-5")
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
