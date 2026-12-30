"""Zoom lens, 6 elements, 39.2 to 106.9 mm, f/3.7 to 10.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (14.44, 7.526253),
    2: (7.51, 28.512593),
    3: (3.3, 63.278906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (3.0714, -5.2676e-05, -3.3138e-07, -6.4284e-09, 0.0, 0.0),
    4: (2.4925, 8.3315e-06, 1.1355e-07, -7.6592e-09, 0.0, 0.0),
    8: (0.041873, 3.8221e-05, 1.83e-07, -8.2327e-10, 1.3128e-11, 1.2224e-13),
    9: (0.027992, -5.3636e-06, -1.5567e-07, -7.5081e-11, 3.0728e-12, 6.8031e-14),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 1.2, 1.80518),  # 1
        (116.889, 0.6, None),
        (22.993, 1.95, 1.583),
        (22.275, 8.53, None),
        (37.773, 2.78, 1.834),  # 5
        (16.795, 3.68, 1.56883),
        (-16.677, d7, None),
        (-86.213, 2.75, 1.583),
        (-56.911, 7.1, None),
        (-11.166, 1.5, 1.72916),  # 10
        (-40.221, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5777800A/example-2")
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
