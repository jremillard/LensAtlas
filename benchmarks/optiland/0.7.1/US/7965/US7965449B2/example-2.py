"""Projection lens, 14 elements, 9.69 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d9, d27
    1: (13.91, 27.2, 0.009508113),
    2: (12.81, 28.3, 0.006822468),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.2, 0.00035901788, 7.1705899e-06, -3.4814398e-07, 1.8047821e-09, 1.0355245e-10, -3.3986528e-13, -2.1942353e-14, -2.4118609e-16, 3.4766505e-18, 8.5829972e-20),
    2: (-4.7978309, 0.00040754623, 8.7196204e-08, -8.3667817e-08, -1.4025236e-09, -2.8280275e-11, -6.9314746e-15, 1.9850066e-14, 4.7298344e-16, 4.6816756e-18, -2.9972958e-19),
    19: (-1.0, 0.0, -5.5028608e-05, -3.210303e-06, -2.6170943e-08, 1.8102967e-08, -2.1669377e-09, 2.5230984e-12, -1.2527294e-13, 0.0, 0.0),
    20: (-1.0, 0.0, -3.323119e-05, -1.1148841e-06, -1.0323282e-07, -4.1577161e-09, 1.3684313e-09, -1.3165964e-10, 1.0519939e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d9, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-71.429, 7.0, 1.491),  # 1
        (-240.742, 10.0, None),
        (44.584, 2.2, 1.51633),
        (24.558, 7.95, None),
        (129.727, 1.8, 1.80518),  # 5
        (17.54, d6, None),
        (-38.292, 1.54, 1.60311),
        (26.038, 6.0, 1.69895),
        (-92.825, d9, None),
        (39.091, 5.0, 1.76182),  # 10
        (234.299, 1.0, None),
        (INF, 7.93, None),
        (22.834, 1.21, 1.7725),
        (17.241, 6.44, 1.48749),
        (-42.943, 0.62, None),  # 15
        (-28.572, 1.73, 1.7725),
        (35.988, 6.55, 1.5168),
        (-22.212, 4.3, None),
        (-67.02, 3.0, 1.51007),
        (-26.862, 0.31, None),  # 20
        (-27.168, 1.5, 1.8061),
        (22.915, 8.89, 1.497),
        (-40.482, 0.4, None),
        (49.274, 9.54, 1.497),
        (-29.548, 12.2, None),  # 25
        (INF, 26.3, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7965449B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
