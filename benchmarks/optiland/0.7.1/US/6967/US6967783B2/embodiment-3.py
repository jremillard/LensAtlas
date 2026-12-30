"""Zoom lens, 5 elements, 100 to 280 mm, f/3.14 to 4.8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10
    1: (387.54, 232.6772),
    2: (28.5, 415.7985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3265017, 1.108616e-08, -4.311875e-13, 4.325617e-18, 1.016506e-23),
    2: (-1.3330598, 1.781621e-07, 6.861265e-13, 3.116119e-19, 8.56317e-26),
    6: (0.1215964, -3.632382e-08, -3.762618e-13, -5.284419e-17, 1.366602e-21),
    7: (-3.8841543, 7.528045e-08, 2.05134e-12, 5.079908e-17, 2.216854e-21),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (2238.588, 29.66, 1.50842),  # 1
        (81.523, 85.84, None),
        (161.43, 29.66, 1.74077),
        (211.873, d4, None),
        (INF, 42.57, None),  # 5
        (113.777, 45.37, 1.50842),
        (-527.853, 28.61, None),
        (INF, 18.67, 1.834),
        (89.055, 62.81, 1.48749),
        (-183.9, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6967783B2/embodiment-3")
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
print(json.dumps(out))
