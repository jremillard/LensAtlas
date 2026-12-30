"""Zoom lens, 8 elements, 39.8988 to 151.9913 mm, f/5.09 to 12.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (1.3, 17.1487, 11.8703),
    2: (5.7458, 11.025, 27.5797),
    3: (13.9369, 5.5126, 50.7532),
    4: (23.3766, 0.8, 75.8184),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.5408, -4.426e-05, 3.7602e-07, -4.715e-09, 2.8538e-10),
    11: (0.0, 2.8935e-05, -5.2001e-07, 1.3119e-08, -1.3694e-10),
    12: (0.0, -1.4187e-05, -5.8498e-07, 1.2158e-08, -1.3066e-10),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (43.2118, 3.3, 1.497),  # 1
        (-39.3784, 0.8, 1.72825),
        (-77.629, d3, None),
        (-18.0367, 0.8, 1.835),
        (6.4775, 3.0, 1.8061),  # 5
        (-153.6756, 1.0, None),
        (INF, 3.2, None),
        (36.6873, 3.5, 1.58313),
        (-7.5545, 0.8, 1.72825),
        (-12.5499, d10, None),  # 10
        (-121.7774, 3.65, 1.68893),
        (-27.3756, 3.95, None),
        (-11.9075, 1.0, 1.755),
        (1000.0, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6271973B1/embodiment-6")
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
