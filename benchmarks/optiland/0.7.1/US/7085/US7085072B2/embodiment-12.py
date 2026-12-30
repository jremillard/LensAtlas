"""Zoom lens, 6 elements, 3.333 to 5.6306 mm, f/2.7962 to 4.1024. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d5, d8, d13, d17
    1: (0.85, 2.34353, 3.03923, 0.85, 0.5),
    2: (1.82902, 1.3645, 2.00769, 1.88154, 0.5),
    3: (2.28639, 0.90714, 0.85, 3.03923, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00017242, 2.8354e-06, -1.4378e-07, 3.2083e-09),
    4: (0.0, 0.0018964, -3.5849e-05, 1.9017e-05, 0.0),
    7: (0.0, 0.00071223, 0.00014077, -2.3581e-05, 0.0),
    9: (0.0, -0.0022441, 2.7904e-05, -3.6935e-06, 0.0),
    13: (0.0, 0.0037428, 0.000265, -6.5423e-06, 0.0),
}  # fmt: skip


def rows(d3, d5, d8, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-18.07, 3.5, 1.8061),  # 1
        (INF, 3.5, 1.8061),
        (INF, d3, None),
        (-4.27, 0.7, 1.4875),
        (9.93, d5, None),  # 5
        (8.01, 0.79, 1.7552),
        (48.23, 0.25, None),
        (INF, d8, None),
        (4.77, 1.89, 1.4875),
        (-6.73, 0.1, None),  # 10
        (9.09, 1.75, 1.6204),
        (-4.35, 3.47, 1.7552),
        (9.44, d13, None),
        (INF, 1.44, 1.5477),
        (INF, 0.2, None),  # 15
        (INF, 0.6, 1.5163),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7085072B2/embodiment-12")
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
