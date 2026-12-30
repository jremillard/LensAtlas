"""Zoom lens, 8 elements, 29 to 77 mm, f/3.3 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16
    1: (31.97, 43.95795),
    2: (17.83, 54.04713),
    3: (1.2, 85.55509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.6147e-05, -2.6675e-08, 1.3573e-11, -3.2468e-13, 1.8136e-16),
}  # fmt: skip


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (50.964, 1.2, 1.72342),  # 1
        (19.092, 5.48, None),
        (39.411, 1.0, 1.60311),
        (20.339, 4.15, None),
        (32.831, 4.11, 1.78472),  # 5
        (100.706, 0.2, None),
        (91.6, 1.8, 1.52538),
        (52.697, d8, None),
        (30.488, 2.98, 1.62299),
        (-1378.414, 0.1, None),  # 10
        (19.895, 3.33, 1.56883),
        (76.761, 2.81, None),
        (-153.487, 5.58, 1.71736),
        (15.603, 1.15, None),
        (29.769, 5.0, 1.51742),  # 15
        (-36.095, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6757108B2/embodiment-2")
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
