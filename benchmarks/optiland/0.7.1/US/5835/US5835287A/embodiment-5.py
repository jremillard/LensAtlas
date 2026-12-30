"""Zoom lens, 4 elements, 31.875 to 48.75 mm, f/7.6 to 9.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d9
    1: (20.987, 12.732, 31.136),
    2: (13.143, 5.712, 37.969),
    3: (9.43, 0.625, 42.869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.41641e-05, 7.80665e-06, -5.38821e-07, 1.27981e-08),
    8: (0.0, -0.000108278, 9.20355e-08, -1.08018e-08, 5.90974e-11),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-65.8088, 1.5, 1.618),  # 1
        (38.3621, d2, None),
        (30.5958, 2.5, 1.49108),
        (-129.2749, 1.25, None),
        (INF, d5, None),  # 5
        (13.6223, 5.0, 1.48749),
        (118.6414, 4.519, None),
        (45.4841, 1.625, 1.58518),
        (16.4576, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835287A/embodiment-5")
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
