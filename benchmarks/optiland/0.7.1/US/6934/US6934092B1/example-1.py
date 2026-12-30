"""Zoom lens, 5 elements, 1 to 3.18 mm, f/2.69 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d11, d13
    1: (2.7, 2.04, 0.53, 0.759563),
    2: (0.43, 0.59, 1.89, 0.761745),
    3: (0.39, 0.29, 2.28, 0.769739),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.752762, -0.014016, 0.012878, -0.00358445, -0.00165803),
    8: (-0.408535, -0.0339944, -0.0536474, 0.0126615, -0.0178521),
    11: (4.02997, 0.129346, -0.0610686, 0.0845058, -0.809831),
}  # fmt: skip


def rows(d6, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (3.038, 0.27, 1.772499),  # 1
        (1.352, 0.31, None),
        (3.049, 0.21, 1.693501),
        (1.329, 0.63, None),
        (2.036, 0.4, 1.698947),  # 5
        (4.03, d6, None),
        (INF, d7, None),
        (1.147, 0.69, 1.583126),
        (-2.254, 0.04, None),
        (-26.583, 0.72, 1.805181),  # 10
        (1.685, d11, None),
        (INF, 0.83, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6934092B1/example-1")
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
