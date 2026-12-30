"""Zoom lens, 5 elements, 39.124 to 87.234 mm, f/4.63 to 7.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (2.872, 16.151, 8.986322),
    2: (11.173, 7.942, 23.461725),
    3: (17.729, 1.2, 43.907271),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.2791, 6.7129e-05, 1.093e-06, -1.2672e-08, 1.6877e-10),
    9: (0.4982, 3.9791e-05, 6.2207e-07, -4.6373e-09, 1.891e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (19.8064, 3.2, 1.72916),  # 1
        (74.5403, 1.7, 1.84666),
        (33.0858, d3, None),
        (INF, 4.5975, None),
        (-7.2916, 1.2486, 1.58144),  # 5
        (-8.4523, 0.1249, None),
        (-78.6267, 4.6873, 1.43875),
        (-12.2356, d8, None),
        (-16.8756, 1.8, 1.497),
        (379.8252, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236522B1/example-6")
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
