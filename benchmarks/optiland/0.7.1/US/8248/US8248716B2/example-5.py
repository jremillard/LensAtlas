"""Camera lens, 7 elements, 12.29 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.6  # no value depends on it

POSITIONS = {  # object distance, d12, d14
    1: (INF, 1.5661, 14.766736),
    2: (151.62, 0.32377, 16.009076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.4762, -6.5417e-05, -4.1244e-06, 2.8294e-09, 0.0, 0.0),
    4: (-0.8336, 0.00034152, -4.1284e-06, 1.1244e-07, -6.1611e-09, 1.0339e-10),
    12: (-1.0884, 5.1215e-05, 6.2967e-07, 8.1825e-09, 2.3403e-11, -2.8727e-13),
}  # fmt: skip


def rows(d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (22.054, 1.3, 1.48749),  # 1
        (10.173, 0.669, None),
        (7.579, 1.5, 1.51633),
        (4.5, 7.473, None),
        (14.326, 1.381, 1.80518),  # 5
        (16.51, 2.988, None),
        (INF, 1.0, None),
        (16.505, 2.175, 1.56384),
        (-16.018, 6.001, None),
        (-12.667, 0.8, 1.84666),  # 10
        (38.302, 3.728, 1.6935),
        (-12.953, d12, None),
        (40.714, 3.035, 1.883),
        (-96.244, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8248716B2/example-5")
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
