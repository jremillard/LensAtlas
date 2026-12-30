"""Zoom lens, 10 elements, 3.73 to 73.85 mm, f/1.85 to 3.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19, d21
    1: (0.6, 20.3, 8.0, 4.9, 1.882238),
    2: (14.87, 6.03, 3.26, 9.64, 1.879283),
    3: (18.9, 2.0, 10.49, 2.41, 1.885622),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    13: (-0.836549, 5.99648e-05, 0.0, -5.66319e-06, 0.0, 8.04577e-07, 0.0, -4.37113e-08, 0.0, 7.82311e-10),
    14: (-62.6116, -0.000110778, 0.0, -5.06022e-05, 0.0, 5.45208e-06, 0.0, -2.67048e-07, 0.0, 4.93758e-09),
}  # fmt: skip


def rows(d5, d11, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (39.186, 1.2, 1.84666),  # 1
        (21.028, 4.9, 1.603112),
        (-417.918, 0.2, None),
        (19.953, 2.8, 1.696797),
        (58.07, d5, None),  # 5
        (26.992, 0.8, 1.882997),
        (6.11, 2.1, None),
        (-12.454, 0.7, 1.772499),
        (7.441, 0.9, None),
        (9.664, 1.75, 1.92286),  # 10
        (37.556, d11, None),
        (INF, 1.5, None),
        (7.538, 3.8, 1.583126),
        (-27.639, 0.2, None),
        (11.506, 0.7, 1.84666),  # 15
        (6.628, d16, None),
        (12.208, 3.3, 1.517417),
        (-6.388, 0.7, 1.84666),
        (-11.262, d19, None),
        (INF, 2.62, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6972909B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
