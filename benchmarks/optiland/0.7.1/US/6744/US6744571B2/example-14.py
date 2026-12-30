"""Zoom lens, 9 elements, 6.548 to 19 mm, f/2.02 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d9, d10, d15, d17
    1: (1.0, 12.59, 7.1, 2.01, 7.249934),
    2: (7.4, 6.19, 4.41, 3.28, 8.665806),
    3: (12.09, 1.5, 1.35, 3.97, 11.044246),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -0.000115802, -2.30929e-06, 9.29778e-08, -1.70572e-09),
    16: (0.0, -0.000150902, 7.59738e-06, -4.34345e-07, 9.2041e-09),
}  # fmt: skip


def rows(d4, d9, d10, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (28.972, 1.5, 1.84666),  # 1
        (19.691, 0.22, None),
        (20.405, 4.96, 1.7725),
        (196.549, d4, None),
        (42.098, 1.0, 1.7725),  # 5
        (7.09, 4.71, None),
        (-42.112, 0.95, 1.5725),
        (7.798, 3.63, 1.801),
        (51.433, d9, None),
        (INF, d10, None),  # 10
        (13.438, 2.85, 1.58913),
        (-33.468, 0.2, None),
        (16.565, 5.0, 1.7725),
        (-9.106, 0.9, 1.68893),
        (7.645, d15, None),  # 15
        (13.914, 5.0, 1.58913),
        (-26.414, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744571B2/example-14")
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
