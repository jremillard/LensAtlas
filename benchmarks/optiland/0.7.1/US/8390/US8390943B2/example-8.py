"""Camera lens, 7 elements, 14.46 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.69  # no value depends on it

POSITIONS = {  # object distance, d11, d13
    1: (INF, 1.44, 12.76),
    2: (157.16, 4.83, 9.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.536, -1.09261e-05, -5.89657e-09, 1.13666e-12),
    2: (-0.166, -2.61853e-05, -2.16439e-06, -2.45117e-08),
    10: (-0.005, -2.11108e-05, 2.61003e-08, 4.76609e-10),
    11: (-0.022, 3.54665e-05, -7.17246e-08, 1.26379e-09),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (125.562, 0.95, 1.53071),  # 1
        (6.9, 1.38, None),
        (20.818, 2.17, 1.834),
        (-20.572, 0.67, 1.48749),
        (96.761, 1.82, None),  # 5
        (INF, 5.19, None),
        (-13.489, 0.82, 1.75211),
        (36.39, 4.58, 1.741),
        (-10.497, 0.12, None),
        (25.598, 3.82, 1.53071),  # 10
        (-24.39, d11, None),
        (-110.17, 1.0, 1.74077),
        (187.683, d13, None),
        (INF, 4.05, 1.51633),
        (INF, 2.07, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390943B2/example-8")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
