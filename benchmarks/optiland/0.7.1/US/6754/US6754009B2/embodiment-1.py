"""Zoom lens, 12 elements, 2.88 to 62.61 mm, f/1.65 to 3.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.14  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d23
    1: (0.6, 17.62, 8.45, 2.0, 2.919828),
    2: (11.43, 6.8, 4.59, 5.86, 2.921859),
    3: (16.15, 2.07, 9.6, 0.86, 2.931439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-3.64446, 0.00106907, -2.54832e-05, -4.4376e-07, 8.28666e-08, -2.48418e-09),
    16: (-12.4914, 0.000300127, -2.90161e-05, 1.24208e-06, 3.45311e-10, -1.429e-09),
}  # fmt: skip


def rows(d5, d13, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (32.796, 0.99, 1.84666),  # 1
        (17.769, 3.5, 1.603112),
        (-260.959, 0.15, None),
        (16.478, 2.4, 1.696797),
        (44.399, d5, None),  # 5
        (49.401, 0.65, 1.834),
        (3.727, 1.81, None),
        (-12.141, 0.55, 1.834807),
        (34.28, 0.64, None),
        (7.976, 2.4, 1.84666),  # 10
        (-7.976, 0.0, 1.84666),
        (-7.976, 0.55, 1.834),
        (13.863, d13, None),
        (INF, 0.8, None),
        (7.058, 3.7, 1.583126),  # 15
        (-22.554, 0.13, None),
        (9.361, 0.6, 1.84666),
        (5.71, d18, None),
        (9.121, 2.8, 1.51633),
        (-5.874, 0.55, 1.805181),  # 20
        (-10.712, d21, None),
        (INF, 3.32, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6754009B2/embodiment-1")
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
