"""Zoom lens, 10 elements, 1 to 15.99 mm, f/1.66 to 3. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d15, d21
    1: (0.24, 5.56, 2.44, 1.912519),
    2: (4.17, 1.63, 1.05, 3.309533),
    3: (5.28, 0.52, 2.29, 2.063166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.163, -0.003933, -0.0001294, 0.0001228, 6.586e-06),
}  # fmt: skip


def rows(d5, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (10.324, 0.3, 1.84666),  # 1
        (5.605, 1.12, 1.603112),
        (-570.906, 0.05, None),
        (5.287, 0.69, 1.712995),
        (14.337, d5, None),  # 5
        (11.454, 0.14, 1.772499),
        (1.251, 0.58, None),
        (-3.076, 0.14, 1.696797),
        (3.076, 0.24, None),
        (3.012, 0.36, 1.84666),  # 10
        (22.652, d11, None),
        (INF, 0.26, None),
        (4.711, 1.36, 1.583126),
        (-2.173, 0.17, 1.834),
        (-4.167, d15, None),  # 15
        (3.347, 0.19, 1.84666),
        (1.938, 0.02, None),
        (2.047, 0.89, 1.583126),
        (-7.052, 0.4, None),
        (INF, 0.79, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5712733A/example-7")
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
