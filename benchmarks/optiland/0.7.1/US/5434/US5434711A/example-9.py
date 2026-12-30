"""Zoom lens, 5 elements, 39.18 to 102 mm, f/4 to 8.3. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d9
    1: (4.02, 18.93, 9.342919),
    2: (12.34, 10.58, 30.741084),
    3: (16.26, 6.67, 51.935115),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.94363e-06, -1.16804e-08, 1.93023e-11),
    5: (0.0, -0.000136991, -4.11833e-07, -2.62701e-08),
    7: (0.0, -3.09498e-05, -5.30566e-07, 8.3814e-09),
    9: (0.0, -2.9431e-05, 4.48673e-08, -2.22366e-10),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-45.291, 1.5, 1.80518),  # 1
        (-92.81, 0.2, None),
        (18.554, 4.15, 1.51633),
        (168.127, d4, None),
        (-22.329, 1.5, 1.80518),  # 5
        (-33.438, 5.5, 1.62374),
        (-12.452, d7, None),
        (-14.559, 1.5, 1.72916),
        (-85.136, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434711A/example-9")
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
