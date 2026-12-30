"""Zoom lens, 10 elements, 1 to 5.97 mm, f/1.85 to 2.15. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d16, d22
    1: (0.2, 2.35, 0.29, 1.06, 0.519788),
    2: (1.79, 0.75, 0.87, 0.48, 0.518139),
    3: (2.24, 0.3, 0.78, 0.57, 0.511688),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.654, -0.05606, -0.01108, 0.01205, -0.01465),
    20: (-0.5997, 0.03118, -0.005914, -0.01378, -0.00186),
}  # fmt: skip


def rows(d5, d11, d14, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (6.447, 0.28, 1.846659),  # 1
        (4.213, 2.16, 1.603112),
        (283.391, 0.04, None),
        (3.153, 1.01, 1.638539),
        (6.691, d5, None),  # 5
        (5.555, 0.12, 1.806098),
        (0.968, 0.46, None),
        (-2.452, 0.12, 1.806098),
        (2.041, 0.21, None),
        (2.255, 0.44, 1.846659),  # 10
        (33.376, d11, None),
        (INF, 0.27, None),
        (2.269, 0.73, 1.583126),
        (-1.858, d14, None),
        (-7.346, 0.2, 1.846659),  # 15
        (3.046, d16, None),
        (1.894, 0.15, 1.846659),
        (1.273, 0.02, None),
        (1.353, 0.85, 1.583126),
        (-2.013, 0.49, None),  # 20
        (INF, 1.05, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6094312A/example-19")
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
