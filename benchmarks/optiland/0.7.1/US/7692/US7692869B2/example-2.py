"""Zoom lens, 14 elements, 7.41 to 73.93 mm, f/3.43 to 5.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d15, d25, d29
    1: (0.921, 16.357, 4.196, 5.219),
    2: (14.676, 3.005, 5.484, 17.285),
    3: (19.187, 0.5, 18.1, 7.173),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.000185391, -2.43083e-06, -7.94612e-09),
    17: (0.0, -3.3897e-05, -2.63181e-08, 0.0),
    23: (0.0, 0.000476221, 1.26398e-06, 3.8931e-08),
    26: (0.0, 1.37369e-05, -2.17983e-06, 0.0),
    27: (0.0, 2.26354e-06, -3.5579e-06, 4.00382e-08),
}  # fmt: skip


def rows(d6, d15, d25, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (35.516, 0.8, 1.84666),  # 1
        (21.158, 0.307, None),
        (21.887, 2.986, 1.4875),
        (244.645, 0.2, None),
        (24.403, 2.456, 1.70724),  # 5
        (200.353, d6, None),
        (-61.699, 0.8, 1.87957),
        (8.735, 7.622, None),
        (INF, 6.618, None),
        (-10.602, 0.7, 1.70144),  # 10
        (25.765, 0.231, None),
        (28.977, 1.658, 1.84666),
        (-20.746, 0.2, None),
        (-4476.075, 0.6, 1.8727),
        (11210.762, d15, None),  # 15
        (INF, 0.5, None),
        (7.985, 4.0, 1.56625),
        (41.008, 2.257, None),
        (9.071, 3.54, 1.497),
        (-6.982, 0.71, 1.84666),  # 20
        (381.52, 1.307, None),
        (-23.246, 3.141, 1.883),
        (17.164, 0.5, None),
        (11.797, 1.738, 1.59701),
        (-142.881, d25, None),  # 25
        (26.735, 5.0, 1.53048),
        (-12.686, 0.5, None),
        (-13.062, 1.0, 1.883),
        (-37.955, d29, None),
        (INF, 1.357, 1.5168),  # 30
        (INF, 1.0, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692869B2/example-2")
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
