"""Zoom lens, 15 elements, 10.51 to 107.09 mm, f/2.86 to 6.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d13, d21, d26, d34
    1: (1.3, 19.9859, 4.2961, 3.5062, 0.507555),
    2: (13.7229, 8.627, 2.3545, 19.6621, 0.516176),
    3: (28.1433, 3.7287, 1.3526, 33.1096, 0.527189),
    4: (33.1977, 1.3, 0.8, 40.3197, 0.537384),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.3973, -4.8418e-05, -5.5604e-07, 9.2367e-09, -9.6754e-11),
    21: (-1.3804, -0.0001635, -1.119e-06, 2.4626e-10, -6.2008e-11),
    23: (-1.1081, 0.00012594, 3.237e-07, -9.0372e-09, 7.219e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (68.3307, 1.2, 1.84666),  # 1
        (44.0048, 4.55, 1.497),
        (-232.1284, 0.5, None),
        (48.2423, 2.67, 1.64),
        (139.7572, d5, None),  # 5
        (600.0, 1.0, 1.80139),
        (11.9202, 3.3, None),
        (-45.1215, 0.85, 1.7725),
        (24.1233, 0.1, None),
        (20.7444, 3.32, 1.84666),  # 10
        (-28.3936, 0.45, None),
        (-21.5377, 0.85, 1.741),
        (90.1818, d13, None),
        (INF, 0.5, None),
        (15.9769, 2.39, 1.603),  # 15
        (-43.6818, 0.1, None),
        (19.9575, 2.48, 1.497),
        (-20.6511, 1.41, 1.883),
        (32.4381, 2.59, None),
        (-9.3107, 1.0, 1.8061),  # 20
        (-11.9161, d21, None),
        (20.8142, 3.48, 1.61881),
        (-21.5704, 0.5, None),
        (19.8759, 3.29, 1.603),
        (-20.4108, 1.33, 1.7725),  # 25
        (13.5829, d26, None),
        (32.197, 2.02, 1.497),
        (89.524, 8.53, None),
        (INF, 1.0, 1.5168),
        (INF, 1.5, None),  # 30
        (INF, 1.87, 1.5168),
        (INF, 0.4, None),
        (INF, 0.7, 1.5168),
        (INF, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7907354B2/embodiment-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
