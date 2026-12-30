"""Zoom lens, 6 elements, 7.89 to 22.74 mm, f/1.84 to 3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (17.52, 6.12, 3.22),
    2: (8.34, 11.18, 2.52),
    3: (1.3, 20.44, 1.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.139, 2.02421e-05, -9.60379e-07, 1.58142e-08, 0.0, 0.0),
    2: (-0.491, -0.000125226, -2.13739e-06, 7.45918e-08, -1.10786e-09, 9.55589e-12),
    6: (-0.367, -0.000110084, -2.26216e-06, 7.28014e-08, -4.77178e-10, 0.0),
    7: (-9.634, 9.98274e-05, -2.11753e-06, 9.22826e-08, -7.79379e-10, 0.0),
    12: (-1.098, 0.00068267, -3.32068e-05, 1.3259e-06, -2.29769e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-24.369, 0.85, 1.7432),  # 1
        (9.86, 2.17, None),
        (23.496, 2.4, 2.0033),
        (-235.853, d4, None),
        (INF, 0.0, None),  # 5
        (7.7, 2.8, 1.59201),
        (-37.265, 0.1, None),
        (9.047, 2.4, 1.883),
        (52.604, 0.5, 1.78472),
        (4.574, d10, None),  # 10
        (171.626, 2.3, 1.52542),
        (-11.651, d12, None),
        (INF, 0.74, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, 1.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7474472B2/example-2")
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
