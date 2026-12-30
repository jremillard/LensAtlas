"""Zoom lens, 11 elements, 1 to 24.54 mm, f/1.65 to 4.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d23
    1: (0.21, 6.25, 3.12, 0.74, 0.9367533),
    2: (5.27, 1.2, 1.23, 2.62, 0.9256678),
    3: (6.23, 0.23, 3.48, 0.37, 0.8913888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-2.99695, 0.0231988, -0.00167619, -0.000545254, 0.00067755, -0.000169552),
    16: (-7.75069, 0.00676237, 0.000145357, 0.000641149, -0.000221028, -2.54219e-05),
}  # fmt: skip


def rows(d5, d13, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (11.033, 0.32, 1.84666),  # 1
        (6.233, 1.34, 1.603112),
        (-77.014, 0.05, None),
        (5.701, 0.69, 1.638539),
        (13.327, d5, None),  # 5
        (6.654, 0.2, 1.834),
        (1.222, 0.69, None),
        (-3.818, 0.17, 1.834807),
        (9.572, 0.12, None),
        (2.639, 0.64, 1.84666),  # 10
        (-3.9, 0.01, None),
        (-3.497, 0.17, 1.804),
        (5.438, d13, None),
        (INF, 0.15, None),
        (2.264, 1.04, 1.583126),  # 15
        (-6.688, 0.05, None),
        (3.418, 0.2, 1.84666),
        (1.995, d18, None),
        (3.275, 0.74, 1.51633),
        (-1.95, 0.17, 1.805181),  # 20
        (-3.563, d21, None),
        (INF, 0.81, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6751028B1/example-2")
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
