"""Zoom lens, 10 elements, 1 to 12 mm, f/1.85 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (0.29, 5.43, 1.72, 0.822475),
    2: (4.29, 1.43, 0.42, 2.129532),
    3: (5.41, 0.31, 1.12, 1.424406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.876, -0.0002094, -0.0001492, -0.0001901, 5.254e-05),
    21: (-4.791, -0.009757, -0.001743, -0.002056, -2.324e-05),
}  # fmt: skip


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (22.442, 0.52, 1.84666),  # 1
        (8.468, 1.53, None),
        (9.177, 1.79, 1.496999),
        (-84.293, 0.06, None),
        (11.858, 0.94, 1.603112),  # 5
        (103.797, 0.06, None),
        (6.779, 0.82, 1.772499),
        (15.808, d8, None),
        (24.112, 0.18, 1.882997),
        (1.877, 0.78, None),  # 10
        (-2.755, 0.18, 1.696797),
        (3.101, 0.27, None),
        (3.933, 0.45, 1.84666),
        (-27.38, d14, None),
        (INF, 0.33, None),  # 15
        (3.248, 0.67, 1.583126),
        (-12.289, d17, None),
        (3.706, 0.21, 1.84666),
        (1.588, 0.04, None),
        (1.722, 0.94, 1.583126),  # 20
        (-4.481, 1.21, None),
        (INF, 1.17, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6049431A/example-4")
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
