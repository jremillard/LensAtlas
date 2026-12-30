"""Zoom lens, 14 elements, 20.5998 to 33.9996 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d11, d16, d25
    1: (16.9829, 3.0032, 3.7664, 9.8752, 39.0047),
    2: (5.7705, 3.0032, 8.7597, 4.8819, 45.2461),
    3: (0.9513, 3.0032, 12.6401, 1.0015, 50.0964),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8
    2: (-0.3, 0.006879, 4.017e-06, 1.607e-09, 1.675e-11),
}  # fmt: skip


def rows(d6, d9, d11, d16, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (66.108, 2.5, 1.77279),  # 1
        (19.873, 12.0, None),
        (-1416.27, 2.2, 1.84042),
        (69.782, 3.5, None),
        (48.748, 5.0, 1.80518),  # 5
        (183.473, d6, None),
        (52.816, 1.2, 1.80518),
        (24.589, 5.5, 1.6228),
        (-68.445, d9, None),
        (34.746, 3.0, 1.713),  # 10
        (83.441, d11, None),
        (-66.127, 1.2, 1.77279),
        (30.846, 4.0, 1.80518),
        (-507.582, 0.2, None),
        (99.379, 2.0, 1.77279),  # 15
        (42.197, d16, None),
        (47.717, 3.5, 1.67003),
        (-64.166, 0.5, None),
        (-372.898, 2.0, 1.80384),
        (37.651, 3.0, None),  # 20
        (-257.673, 3.0, 1.6935),
        (-54.059, 0.2, None),
        (63.044, 7.5, 1.61272),
        (-20.431, 1.7, 1.86074),
        (-48.705, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5276553A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
