"""Zoom lens, 8 elements, 29.016 to 120.908 mm, f/5.79 to 15.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.14, 6.614029),
    2: (5.0, 36.158776),
    3: (1.04, 96.02233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 6.28265e-06, 1.22448e-06, 1.72332e-08, -3.54339e-10),
    8: (0.0, 6.27147e-05, 1.41073e-06, 4.72045e-09, -1.35198e-10),
    10: (7.725, 7.38622e-05, -2.55344e-07, 7.82592e-09, -1.37482e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-17.817, 1.3, 1.804),  # 1
        (9.854, 4.33, 1.70154),
        (-140.027, 0.2, None),
        (16.159, 1.3, 1.69895),
        (10.451, 3.73, 1.48749),  # 5
        (-115.408, 1.81, None),
        (22.554, 3.69, 1.58313),
        (-23.66, 0.95, None),
        (INF, d9, None),
        (-63.591, 1.8, 1.52542),  # 10
        (-70.359, 0.6, None),
        (-70.359, 2.6, 1.64769),
        (-27.718, 3.8, None),
        (-10.612, 1.52, 1.741),
        (-110.575, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906869B2/example-4")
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
