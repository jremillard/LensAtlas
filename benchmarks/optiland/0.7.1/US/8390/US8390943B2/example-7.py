"""Camera lens, 7 elements, 17.1 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.81  # no value depends on it

POSITIONS = {  # object distance, d11, d13
    1: (INF, 1.41, 15.34),
    2: (154.93, 9.88, 6.87),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.149, -4.30218e-07, -1.9107e-09, -1.12997e-08),
    2: (0.0, -1.09661e-07, 1.92319e-06, -1.45954e-07),
    10: (-0.009, -3.20893e-05, 2.74308e-08, 3.01212e-11),
    11: (-0.007, 6.07754e-06, -3.48783e-08, 6.28869e-10),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (29.856, 0.95, 1.53071),  # 1
        (7.695, 1.38, None),
        (25.972, 2.51, 1.834),
        (-23.01, 0.69, 1.48749),
        (87.649, 1.82, None),  # 5
        (INF, 4.13, None),
        (-10.936, 0.88, 1.75211),
        (37.206, 5.07, 1.741),
        (-10.225, 0.12, None),
        (32.122, 3.65, 1.53071),  # 10
        (-28.137, d11, None),
        (-192.861, 1.0, 1.74077),
        (308.172, d13, None),
        (INF, 4.05, 1.51633),
        (INF, 2.07, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390943B2/example-7")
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
