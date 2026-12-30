"""Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d13
    1: (11.8478, 3.0, 3.0702),
    2: (6.7318, 4.2371, 6.9491),
    3: (2.0, 7.7149, 8.2032),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00042589, -1.7596e-06, 1.3861e-08),
    9: (0.0, -0.00036948, -7.2199e-07, -2.2995e-06),
    11: (0.0, 0.0010175, 2.5026e-06, 3.6653e-08),
    15: (0.0, 0.00093996, -1.6153e-05, 2.5735e-07),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-11.81, 11.0, 1.5091),  # 1
        (INF, 0.78, None),
        (-7.63, 1.1, 1.744),
        (7.85, 2.11, 1.6889),
        (-20.65, d5, None),  # 5
        (6.33, 2.04, 1.5163),
        (-97.15, 0.1, None),
        (INF, 1.4, None),
        (6.95, 1.97, 1.4875),
        (-14.09, 1.1, 1.7552),  # 10
        (48.49, d11, None),
        (39.94, 1.3, 1.7552),
        (4.42, d13, None),
        (35.19, 2.3, 1.6727),
        (-7.17, 0.1, None),  # 15
        (INF, 1.2, 1.5163),
        (INF, 1.34, 1.5477),
        (INF, 0.3, None),
        (INF, 0.75, 1.5163),
        (INF, 1.19, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7079328B2/embodiment-17")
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
