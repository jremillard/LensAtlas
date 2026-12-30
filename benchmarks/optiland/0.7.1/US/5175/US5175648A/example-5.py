"""Zoom lens, 10 elements, 29.08 to 68.23 mm, f/3.28 to 6.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (9.38, 7.7, 9.64),
    2: (4.93, 4.78, 21.11),
    3: (0.6, 3.2, 36.65),
}

ASPHERES = {  # surface: K, A4, A6
    10: (8.14291, 3.56765e-05, 2.18286e-07),
    14: (-0.469015, 5.85236e-05, 4.36953e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-52.067, 1.0, 1.7725),  # 1
        (54.493, 0.2, None),
        (28.512, 1.0, 1.8061),
        (15.399, 2.05, None),
        (19.494, 5.0, 1.6727),  # 5
        (100.245, d6, None),
        (21.667, 3.5, 1.51633),
        (-114.373, 0.3, None),
        (27.197, 1.5, 1.492),
        (32.606, 1.0, None),  # 10
        (73.592, 1.93, 1.72825),
        (15.834, 6.62, 1.51633),
        (-18.405, d13, None),
        (-34.369, 1.5, 1.492),
        (-38.834, 1.0, None),  # 15
        (-477.751, 5.5, 1.76182),
        (-34.486, 3.4, None),
        (-11.326, 1.2, 1.804),
        (-4438.286, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175648A/example-5")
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
