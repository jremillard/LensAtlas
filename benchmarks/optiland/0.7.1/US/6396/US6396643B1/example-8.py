"""Zoom lens, 8 elements, 39.769 to 141.534 mm, f/5.17 to 15.73. Optiland 0.7.1.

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

POSITIONS = {  # d10, d16
    1: (9.0748, 7.301),
    2: (3.7535, 31.342),
    3: (0.95, 76.417),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    4: (0.0, -4.7932e-06, -1.5724e-07, 8.0268e-09, -1.2339e-10),
    10: (0.0, 0.00020724, -8.1876e-07, 2.5244e-08, 2.364e-09),
    11: (0.0, 0.00064048, -1.1422e-05, 1.3099e-07, -4.0209e-10),
    13: (3.2819, -0.00072041, 3.9678e-06, 9.7572e-08, -1.5487e-09),
    14: (0.0, -0.00029184, -1.4884e-06, 8.599e-08, -7.396e-10),
    15: (0.0, 2.4059e-06, 2.0338e-07, 1.7533e-08, -2.6156e-12),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-12.4545, 0.6, 1.788),  # 1
        (-21.6943, 0.2, None),
        (13.5496, 2.7, 1.497),
        (-11.9825, 0.0, None),
        (-11.925, 0.77, 1.618),  # 5
        (-19.0283, 3.0296, None),
        (INF, 0.6, None),
        (36.2518, 0.777, 1.7725),
        (11.1903, 3.1091, 1.53996),
        (-101.216, d10, None),  # 10
        (-22.5859, 0.8372, 1.7859),
        (222.3871, 1.057, None),
        (29.4642, 3.6, 1.84666),
        (-105.1623, 3.8231, None),
        (-9.5833, 1.2, 1.7725),  # 15
        (-30.6791, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6396643B1/example-8")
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
