"""Zoom lens, 9 elements, 4.14 to 38.8 mm, f/3.33 to 6.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d10, d15, d17
    1: (0.3, 13.7, 4.444, 2.798),
    2: (9.334, 2.344, 4.682, 7.431),
    3: (15.386, 0.37, 15.039, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.74363e-05, -6.46144e-08, 0.0),
    4: (0.0, 1.79995e-05, 0.0, 0.0),
    11: (-0.7075, -0.000447347, -1.18516e-05, -5.77305e-07),
    16: (0.0, -0.000152099, 1.44511e-05, -2.74463e-07),
}  # fmt: skip


def rows(d4, d10, d15, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (105.806, 0.5, 1.84666),  # 1
        (36.418, 0.1, None),
        (14.593, 3.2, 1.61881),
        (-94.041, d4, None),
        (34.102, 0.4, 1.91082),  # 5
        (4.83, 2.604, None),
        (-35.946, 0.4, 1.618),
        (9.689, 0.1, None),
        (7.925, 1.324, 2.00272),
        (23.377, d10, None),  # 10
        (5.322, 1.465, 1.60606),
        (-16.652, 0.1, None),
        (6.399, 1.414, 1.6968),
        (-8.225, 0.35, 1.69895),
        (3.348, d15, None),  # 15
        (9.683, 1.546, 1.55332),
        (135.313, d17, None),
        (INF, 0.8, 1.5168),
        (INF, 0.7, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8085480B2/table-2")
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
