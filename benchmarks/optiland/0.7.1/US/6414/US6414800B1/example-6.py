"""Zoom lens for video cameras, 13 elements, 1 to 8 mm, f/2.82 to 2.83. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d21, d28
    1: (0.14, 3.05, 1.27, 1.424817),
    2: (2.31, 0.88, 0.52, 2.172388),
    3: (2.92, 0.27, 0.76, 1.920602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.39049, -0.0227386, -0.00157114, 0.040605, -0.0757345),
    25: (-107.179, -0.0114345, 0.00464051, -0.0116339, 0.0115046),
}  # fmt: skip


def rows(d5, d13, d21, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (8.06, 0.29, 1.84666),  # 1
        (4.392, 1.15, 1.603112),
        (-97.964, 0.03, None),
        (3.844, 0.68, 1.696797),
        (10.851, d5, None),  # 5
        (4.503, 0.14, 1.806098),
        (1.151, 0.73, None),
        (-2.412, 0.13, 1.701536),
        (10.092, 0.07, None),
        (1.846, 0.51, 1.84666),  # 10
        (-5.031, 0.05, None),
        (-2.572, 0.1, 1.772499),
        (2.756, d13, None),
        (INF, 0.34, None),
        (2.599, 0.34, 1.583126),  # 15
        (22.473, 0.17, None),
        (8.886, 0.12, 1.846668),
        (4.469, 0.08, None),
        (-21.463, 0.29, 1.48749),
        (-3.041, 0.34, None),  # 20
        (INF, d21, None),
        (3.143, 0.51, 1.48749),
        (-1.816, 0.12, 1.84666),
        (-3.287, 0.08, None),
        (-17.142, 0.25, 1.583126),  # 25
        (-4.266, 0.51, None),
        (INF, 0.68, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414800B1/example-6")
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
