"""Compact camera zoom lens, 39-116 mm, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (3.03, 10.68, 8.76),
    2: (7.82, 5.9, 23.71),
    3: (11.29, 2.42, 50.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 1.2762e-05, -4.97238e-06, 1.26964e-06, -7.7296e-08, 1.86719e-09),
    11: (0.0, 0.000167908, 4.54365e-06, -3.30046e-07, 4.20568e-08, -1.47647e-09),
    13: (0.0, -1.51277e-06, -5.88937e-06, 3.27424e-07, -5.75712e-09, 4.01059e-11),
    14: (0.0, -0.000160937, -2.12396e-06, 8.28497e-08, -1.00913e-09, 5.77901e-12),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-35.525, 1.0, 1.84666),  # 1
        (-57.107, 0.2, None),
        (18.026, 3.13, 1.497),
        (-313.711, d4, None),
        (-16.589, 1.0, 1.801),  # 5
        (26.787, 0.2, None),
        (12.954, 3.4, 1.60342),
        (-10.075, 1.0, 1.788),
        (-40.238, 0.2, None),
        (68.571, 2.5, 1.58313),  # 10
        (-14.119, 0.8, None),
        (INF, d12, None),
        (-71.996, 2.5, 1.58423),
        (-72.817, 4.26, None),
        (-9.0, 1.5, 1.741),  # 15
        (-39.797, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6710935B2/example-2")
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
