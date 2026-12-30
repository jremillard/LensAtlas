"""Zoom projection lens, 10 elements, 28.9 to 82 mm, f/4.13 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19
    1: (35.36, 1.86, 12.77, 38.928471),
    2: (12.77, 7.37, 7.27, 51.545452),
    3: (1.1, 12.74, 1.9, 72.605632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 2.7875e-05, 1.33153e-07, -1.58437e-09, 9.93954e-12),
}  # fmt: skip


def rows(d6, d11, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (44.569, 1.8, 1.666718),  # 1
        (19.439, 8.76, None),
        (-83.196, 1.6, 1.622992),
        (53.624, 0.15, None),
        (31.347, 2.81, 1.84666),  # 5
        (59.986, d6, None),
        (37.347, 1.0, 1.84666),
        (20.84, 3.82, 1.603112),
        (-109.25, 0.1, None),
        (33.997, 2.42, 1.622992),  # 10
        (-289.876, d11, None),
        (INF, 1.71, None),
        (-89.465, 0.8, 1.666718),
        (11.81, 2.95, 1.762001),
        (54.376, d15, None),  # 15
        (-81.002, 1.0, 1.58306),
        (148.189, 0.72, None),
        (-129.191, 2.18, 1.51633),
        (-25.978, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710931B1/example-7")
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
