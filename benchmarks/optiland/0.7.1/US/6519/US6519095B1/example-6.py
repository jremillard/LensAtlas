"""Zoom lens, 8 elements, 39.308 to 154.332 mm, f/4.65 to 12.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (2.054, 14.04, 6.95327),
    2: (9.748, 6.858, 25.05133),
    3: (15.452, 1.25, 68.238165),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00010606, 1.1505e-06, -1.781e-08, 7.3914e-10),
    14: (0.0, 2.5936e-05, 6.1143e-07, -6.8854e-09, 5.808e-11),
    16: (0.0, 4.8128e-05, 1.2246e-09, 8.1812e-10, 2.2243e-11),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (18.902, 4.756, 1.497),  # 1
        (-61.567, 0.1, None),
        (-74.526, 1.15, 1.8044),
        (102.058, d4, None),
        (-18.996, 1.0, 1.79952),  # 5
        (32.63, 0.2, None),
        (40.945, 1.5, 1.68893),
        (-38.149, 3.208, None),
        (74.33, 2.07, 1.48749),
        (-11.493, 0.5, None),  # 10
        (INF, d11, None),
        (-119.696, 1.0, 1.7725),
        (246.351, 0.481, None),
        (-64.344, 2.78, 1.78472),
        (-30.758, 3.985, None),  # 15
        (-10.526, 1.12, 1.741),
        (-51.031, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6519095B1/example-6")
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
