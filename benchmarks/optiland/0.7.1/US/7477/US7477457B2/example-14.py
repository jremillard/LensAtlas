"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.13 to 4.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d13, d16, d18
    1: (0.72, 10.56, 0.23, 2.76, 2.86),
    2: (4.62, 3.3, 0.57, 7.67, 3.0),
    3: (13.21, 0.78, 0.43, 9.68, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000192323, -4.86162e-06, 5.55922e-08, -2.22548e-10),
    6: (0.0, 9.52228e-05, 2.45561e-05, -1.19859e-06, 6.02161e-09),
    9: (0.02, 0.000306753, -6.37184e-07, 2.66117e-08, 0.0),
    12: (0.0, -0.000926843, 3.04592e-05, -6.90151e-06, 7.46676e-07),
    13: (0.0, 0.000628294, 5.21648e-05, -1.31953e-05, 1.46113e-06),
    17: (0.0, -6.81284e-06, 1.02822e-05, -3.09403e-07, 4.47496e-09),
}  # fmt: skip


def rows(d4, d10, d13, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (19.959, 0.8, 1.92286),  # 1
        (15.153, 0.19, None),
        (16.567, 3.19, 1.76802),
        (328.834, d4, None),
        (-66.705, 0.82, 1.883),  # 5
        (6.014, 2.67, None),
        (-97.974, 1.95, 2.0017),
        (-12.905, 0.12, None),
        (-10.476, 0.67, 1.816),
        (-36.471, d10, None),  # 10
        (INF, 0.1, None),
        (5.598, 2.7, 1.58913),
        (-10.2, d13, None),
        (5.893, 1.42, 1.59201),
        (20.687, 0.8, 2.00069),  # 15
        (3.68, d16, None),
        (18.589, 2.07, 1.7433),
        (-26.724, d18, None),
        (INF, 0.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.36, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477457B2/example-14")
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
