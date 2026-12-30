"""Wide-angle lens, 11 elements, 18.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.87  # no value depends on it

POSITIONS = {  # object distance, d8, d13
    1: (INF, 11.428, 7.385),
    2: (162.69, 12.34, 6.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 9.35e-06, -5.683e-09, -1.503e-11, -3.274e-14),
    20: (0.0, 2.971e-05, 1.32e-07, -7.775e-11, 0.0),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (38.017, 1.3, 1.7725),  # 1
        (17.129, 3.986, None),
        (29.675, 1.4, 1.804),
        (16.14, 4.978, None),
        (32.243, 3.262, 1.70154),  # 5
        (155.305, 0.268, None),
        (179.131, 1.3, 1.6968),
        (15.708, d8, None),
        (36.669, 7.0, 1.62004),
        (-22.793, 1.5, 1.804),  # 10
        (-610.631, 0.2, None),
        (24.696, 5.0, 1.51742),
        (-42.53, d13, None),
        (43.829, 4.102, 1.48749),
        (-16.217, 1.4, 1.84666),  # 15
        (-40.453, 3.908, None),
        (496.045, 1.3, 1.834),
        (24.654, 0.281, None),
        (30.148, 3.454, 1.58636),
        (-38.396, 36.400741, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6687061B2/embodiment-7")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
