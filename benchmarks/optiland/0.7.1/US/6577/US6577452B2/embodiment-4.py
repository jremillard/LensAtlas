"""Zoom lens, 7 elements, 39.9007 to 123.5028 mm, f/5.74 to 11.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (2.2046, 13.2667, 11.1723),
    2: (8.5849, 5.131, 37.1314),
    3: (14.3349, 0.8, 57.5245),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-2.8225, -5.2595e-05, 2.5053e-06, -1.923e-07, 5.4444e-09),
    11: (-10.0, 5.5733e-05, 1.4444e-07, -3.4156e-11, -4.6939e-11),
    12: (8.7109, 1.1916e-05, 1.0025e-06, -2.1225e-08, 1.3722e-10),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (23.2943, 2.8, 1.497),  # 1
        (-42.396, 0.8, 1.6727),
        (-144.4834, d3, None),
        (-15.7429, 1.25, 1.83481),
        (30.634, 1.6, 1.62004),  # 5
        (-45.2733, 2.65, None),
        (INF, 1.0, None),
        (25.9836, 2.2, 1.5145),
        (-13.8869, 0.1, None),
        (INF, d10, None),  # 10
        (-89.3279, 2.3, 1.68893),
        (-26.9718, 3.6, None),
        (-9.2997, 1.0, 1.804),
        (-59.7582, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577452B2/embodiment-4")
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
