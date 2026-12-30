"""Zoom lens, 7 elements, 7.86 to 22.52 mm, f/1.86 to 3.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.39  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (21.8, 6.3, 1.64),
    2: (9.68, 7.92, 3.31),
    3: (1.69, 17.36, 4.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.000170392, -2.36418e-06, 1.14962e-08, 3.13033e-10, -5.19506e-12, 2.48049e-14),
    3: (0.0, 0.000133513, -1.87741e-06, 1.49663e-08, 3.63709e-11, 0.0, 0.0),
    4: (0.597, -0.000174298, -1.34175e-06, -8.12069e-08, -2.96234e-09, 0.0, 0.0),
    5: (0.0, -7.7674e-05, -8.1852e-07, -1.51793e-07, -4.25649e-10, 0.0, 0.0),
    10: (0.0, -0.000334112, 1.72489e-06, -1.12625e-07, 0.0, 0.0, 0.0),
    11: (0.0, -0.000682941, 3.40824e-06, -5.60943e-08, 0.0, 0.0, 0.0),
    12: (0.0, -0.00184764, 5.24923e-05, -3.73324e-06, 1.00779e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-29.732, 0.9, 1.6935),  # 1
        (14.601, 1.8, 1.83918),
        (27.894, d3, None),
        (12.843, 2.2, 1.7432),
        (-99.138, 0.8, None),  # 5
        (INF, 0.2, None),
        (7.183, 2.15, 1.883),
        (29.767, 0.5, 1.8081),
        (5.037, d9, None),
        (10.779, 2.57, 1.6935),  # 10
        (42.476, d11, None),
        (40.0, 1.0, 1.52542),
        (30.242, 1.0, None),
        (INF, 0.74, 1.54771),
        (INF, 0.5, None),  # 15
        (INF, 0.5, 1.51633),
        (INF, 0.41, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474472B2/example-7")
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
