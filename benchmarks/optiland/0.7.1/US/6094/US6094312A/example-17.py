"""Zoom lens, 10 elements, 1 to 5.98 mm, f/1.85 to 2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d16, d21
    1: (0.2, 2.31, 0.3, 1.02, 0.542724),
    2: (1.76, 0.75, 0.86, 0.46, 0.534224),
    3: (2.2, 0.3, 0.72, 0.6, 0.538465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.654, -0.05302, -0.011, 0.01205, -0.01465),
    19: (-0.5996, 0.02852, -0.005979, -0.01379, -0.00186),
}  # fmt: skip


def rows(d5, d11, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (6.182, 0.28, 1.846659),  # 1
        (4.042, 1.72, 1.603112),
        (-391.245, 0.04, None),
        (2.986, 0.98, 1.603112),
        (6.235, d5, None),  # 5
        (6.112, 0.12, 1.806098),
        (0.975, 0.46, None),
        (-2.51, 0.12, 1.806098),
        (2.066, 0.21, None),
        (2.259, 0.44, 1.846659),  # 10
        (26.76, d11, None),
        (INF, 0.27, None),
        (2.257, 0.73, 1.583126),
        (-1.874, d14, None),
        (-6.651, 0.2, 1.806098),  # 15
        (2.89, d16, None),
        (1.825, 0.15, 1.846659),
        (1.057, 0.85, 1.583126),
        (-1.989, 0.49, None),
        (INF, 1.05, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094312A/example-17")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
