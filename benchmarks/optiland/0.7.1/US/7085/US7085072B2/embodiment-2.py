"""Zoom lens, 6 elements, 3.333 to 5.7504 mm, f/2.7957 to 3.7269. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d10, d14
    1: (0.85, 6.61252, 3.86484, 0.5),
    2: (3.37989, 2.8688, 5.07867, 0.5),
    3: (3.98927, 0.85, 6.4881, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0015585, -2.0366e-05, 7.5634e-07, -1.2964e-08),
    4: (0.0, -0.0039315, 2.2333e-06, 1.0373e-05, 0.0),
    6: (0.0, -0.0026595, 0.00013831, 1.3943e-05, 0.0),
    8: (0.0, -0.0011893, -7.7499e-06, 6.3923e-07, 0.0),
    10: (0.0, 0.0052402, 0.00020206, 0.00011566, 0.0),
}  # fmt: skip


def rows(d3, d6, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-6.75, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (-43.68, d3, None),
        (59.08, 0.86, 1.5673),
        (3.31, 1.48, 1.7552),  # 5
        (6.77, d6, None),
        (INF, 0.0, None),
        (3.45, 4.12, 1.6204),
        (-3.22, 0.7, 1.7552),
        (-20.75, d10, None),  # 10
        (INF, 1.44, 1.5477),
        (INF, 0.2, None),
        (INF, 0.6, 1.5163),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-2")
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
