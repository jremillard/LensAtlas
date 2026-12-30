"""Zoom lens, 7 elements, 39.9011 to 129.0071 mm, f/5.23 to 12. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d13
    1: (1.3, 15.4437, 10.4618),
    2: (5.5244, 7.2327, 34.2273),
    3: (7.5843, 5.0473, 43.9949),
    4: (12.2785, 1.0, 65.3252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (5.6429, 4.3684e-05, 3.8891e-06, -1.4583e-07, 5.0827e-09),
    9: (-2.2589, 3.5316e-05, 4.7201e-06, -1.9727e-07, 6.3548e-09),
    10: (-10.0, 3.2681e-05, 1.1056e-06, -1.9727e-08, 1.2038e-10),
    11: (-0.3404, -2.8972e-05, 1.24e-06, -2.5194e-08, 9.8036e-11),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (26.4241, 3.2, 1.497),  # 1
        (-41.4416, 0.8, 1.69895),
        (-90.8209, d3, None),
        (-16.1776, 0.8, 1.83481),
        (37.1694, 3.0, 1.59551),  # 5
        (-30.1045, 3.25, None),
        (INF, 1.0, None),
        (35.0282, 2.1, 1.5145),
        (-16.2556, d9, None),
        (-202.7946, 2.4, 1.68893),  # 10
        (-33.8494, 3.85, None),
        (-11.4234, 1.0, 1.804),
        (-187.8519, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6271973B1/embodiment-1")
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
