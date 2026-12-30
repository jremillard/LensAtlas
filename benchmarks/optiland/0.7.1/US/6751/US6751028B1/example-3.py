"""Zoom lens, 12 elements, 1 to 19.99 mm, f/1.85 to 3.52. Optiland 0.7.1.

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
    1: (0.21, 6.0, 2.78, 0.73, 0.9053066),
    2: (4.9, 1.3, 1.13, 2.39, 0.8990889),
    3: (5.79, 0.41, 2.9, 0.61, 0.9128592),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-2.50798, 0.0204055, -0.00287508, -0.000623936, 0.0010818, -0.000236535),
    16: (-8.84264, 0.00694108, -0.00362483, 0.00184163, -1.00394e-05, -9.76033e-05),
}  # fmt: skip


def rows(d5, d13, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (11.418, 0.32, 1.84666),  # 1
        (6.159, 1.28, 1.603112),
        (-54.401, 0.05, None),
        (5.371, 0.68, 1.638539),
        (13.218, d5, None),  # 5
        (11.86, 0.2, 1.834),
        (1.266, 0.58, None),
        (-4.968, 0.17, 1.804),
        (4.967, 0.15, None),
        (2.681, 0.59, 1.84666),  # 10
        (-5.821, 0.03, None),
        (-4.397, 0.17, 1.772499),
        (8.565, d13, None),
        (INF, 0.24, None),
        (2.197, 0.88, 1.583126),  # 15
        (-6.237, 0.07, None),
        (3.23, 0.2, 1.805181),
        (1.899, d18, None),
        (3.521, 0.61, 1.51633),
        (-1.986, 0.17, 1.805181),  # 20
        (-3.697, d21, None),
        (INF, 0.8, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6751028B1/example-3")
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
