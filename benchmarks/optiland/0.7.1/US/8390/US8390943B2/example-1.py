"""Camera lens, 7 elements, 17.34 mm, f/2.89. Optiland 0.7.1.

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
    1: (INF, 1.405, 14.95),
    2: (155.25, 4.75, 11.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.012, -1.72584e-09, 1.61391e-07, -6.62397e-09),
    2: (0.002, -1.70425e-09, 1.61644e-06, -9.27089e-08),
    10: (-0.01, -3.46439e-05, 2.96282e-08, -9.18617e-14),
    11: (-0.015, 1.40993e-05, -7.71734e-08, 9.43176e-10),
}  # fmt: skip


def rows(d11, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (29.202, 0.95, 1.53071),  # 1
        (7.525, 1.38, None),
        (26.121, 2.34, 1.834),
        (-23.499, 0.69, 1.48749),
        (92.385, 1.82, None),  # 5
        (INF, 4.13, None),
        (-11.943, 0.85, 1.75211),
        (67.908, 5.14, 1.741),
        (-10.224, 0.12, None),
        (29.259, 3.85, 1.53071),  # 10
        (-26.799, d11, None),
        (-87.241, 1.0, 1.74077),
        (150.774, d13, None),
        (INF, 4.05, 1.51633),
        (INF, 2.07, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8390943B2/example-1")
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
