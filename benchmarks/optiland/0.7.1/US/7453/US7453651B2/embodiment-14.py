"""Zoom lens, 6 elements, 5.74 to 16.31 mm, f/2.85 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (11.12, 7.87, 0.55, 0.507568),
    2: (5.28, 9.31, 2.5, 0.486938),
    3: (1.85, 11.19, 5.96, 0.469474),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00163151, -0.000100502, 3.37683e-06, -6.06524e-08, 4.67277e-10),
    2: (0.0, 0.00126724, -6.61339e-05, -5.52541e-06, 4.08824e-07, -1.04791e-08),
    5: (0.0, -0.000713781, -6.17511e-06, -8.38866e-07, 0.0, 0.0),
    6: (0.0, 0.000731634, -1.08828e-05, 1.86923e-08, 0.0, 0.0),
    11: (0.0, -0.0100779, -0.000846732, 0.000295944, -4.01892e-05, 1.78577e-06),
    12: (0.0, -0.0111873, 0.000339987, 2.60776e-05, -5.33907e-06, 2.1427e-07),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-200.0, 1.0, 1.80139),  # 1
        (4.926, 1.96, None),
        (8.078, 1.32, 1.92286),
        (13.252, d4, None),
        (6.802, 1.54, 1.5924),  # 5
        (-9.234, 1.21, None),
        (-12.652, 0.67, 2.0816),
        (18.85, 0.45, None),
        (32.351, 1.3, 1.51823),
        (-5.72, d10, None),  # 10
        (-44.329, 1.09, 1.5247),
        (19.649, d12, None),
        (INF, 0.64, 1.54892),
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453651B2/embodiment-14")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
