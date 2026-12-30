"""Zoom lens, 10 elements, 1 to 12.05 mm, f/1.85 to 2.13. Optiland 0.7.1.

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
    1: (0.2, 5.14, 1.86, 0.808855),
    2: (3.97, 1.38, 0.52, 2.156814),
    3: (5.03, 0.31, 1.25, 1.427155),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.955, -3.125e-06, -0.0001433, -0.0002042, 5.773e-05),
    21: (-4.659, -0.009695, -0.00138, -0.002223, -0.000509),
}  # fmt: skip


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (21.017, 0.48, 1.84666),  # 1
        (8.436, 1.53, None),
        (9.106, 1.55, 1.496999),
        (-70.657, 0.06, None),
        (11.824, 0.89, 1.603112),  # 5
        (122.697, 0.06, None),
        (6.665, 0.74, 1.772499),
        (16.411, d8, None),
        (18.312, 0.18, 1.882997),
        (1.883, 0.76, None),  # 10
        (-2.716, 0.18, 1.696797),
        (3.207, 0.27, None),
        (4.059, 0.45, 1.84666),
        (-296.135, d14, None),
        (INF, 0.33, None),  # 15
        (3.221, 0.67, 1.583126),
        (-12.42, d17, None),
        (3.574, 0.21, 1.84666),
        (1.589, 0.04, None),
        (1.73, 0.94, 1.583126),  # 20
        (-4.439, 1.21, None),
        (INF, 1.17, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6049431A/example-2")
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
