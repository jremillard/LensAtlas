"""Camera lens, 7 elements, 17.4 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.82  # no value depends on it

POSITIONS = {  # object distance, d11, d13
    1: (INF, 1.8, 14.86),
    2: (155.67, 6.87, 9.79),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-8.323, 1.43803e-05, 2.70208e-08, -1.15996e-09),
    11: (9.024, 3.74844e-05, -5.71708e-10, -4.43968e-11),
    12: (-2.677, 1.02373e-05, -6.51161e-08, 4.34427e-10),
    13: (-1.407, 7.77734e-07, 7.60175e-08, 0.0),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.84, 0.56, 1.48749),  # 1
        (7.43, 1.88, None),
        (18.522, 2.1, 1.834),
        (-22.398, 0.86, 1.56732),
        (22.062, 1.84, None),  # 5
        (INF, 3.9, None),
        (-12.226, 1.64, 1.75265),
        (20.027, 5.42, 1.72669),
        (-11.18, 0.15, None),
        (37.205, 2.23, 1.7432),  # 10
        (-38.408, d11, None),
        (-82.0, 1.0, 1.53071),
        (168.0, d13, None),
        (INF, 4.05, 1.51633),
        (INF, 2.04, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390943B2/example-4")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
