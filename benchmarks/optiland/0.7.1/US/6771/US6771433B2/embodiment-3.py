"""Zoom lens, 9 elements, 4.33 to 10.19 mm, f/2.67 to 4.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (10.82, 1.44, 3.25, 1.000171),
    2: (5.24, 5.66, 2.889, 1.000279),
    3: (1.4, 11.33, 2.748, 1.000413),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.0017848, 2.57794e-06, -1.85124e-05, 2.70432e-06, -2.2054e-07, 4.63624e-09, 3.18005e-10, -1.58854e-11),
    8: (0.0, -0.000295071, -3.13869e-05, 5.35642e-06, -4.09858e-07, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -0.000331876, 2.64955e-05, -1.9949e-06, 5.74717e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (53.342, 1.03, 1.7725),  # 1
        (8.037, 0.73, None),
        (13.775, 1.0, 1.7433),
        (4.214, 1.45, None),
        (8.951, 1.99, 1.74077),  # 5
        (INF, d6, None),
        (INF, 1.0, None),
        (5.685, 3.04, 1.8061),
        (-12.982, 0.8, 1.84666),
        (5.15, 0.35, None),  # 10
        (12.099, 1.66, 1.497),
        (-12.099, 0.12, None),
        (-71.229, 1.3, 1.497),
        (-14.821, d14, None),
        (10.924, 1.81, 1.497),  # 15
        (273.119, d16, None),
        (INF, 3.25, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771433B2/embodiment-3")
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
