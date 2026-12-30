"""Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d18
    1: (37.91, 1.1, 36.992013),
    2: (16.71, 8.32, 36.993513),
    3: (2.0, 17.74, 36.984498),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.5031e-06, -3.9697e-11, 3.3988e-13, -4.6099e-15),
}  # fmt: skip


def rows(d7, d15, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (63.377, 2.0, 1.834),  # 1
        (25.871, 8.18, None),
        (789.315, 1.9, 1.7725),
        (67.202, 0.1, None),
        (31.77, 0.5, 1.58921),  # 5
        (36.45, 4.69, 1.80518),
        (77.825, d7, None),
        (31.031, 4.03, 1.7725),
        (-420.942, 2.7, None),
        (22.268, 3.43, 1.7725),  # 10
        (68.048, 1.04, None),
        (-328.39, 5.0, 1.80518),
        (16.156, 4.27, None),
        (134.754, 2.49, 1.58144),
        (-42.066, d15, None),  # 15
        (-49.53, 1.92, 1.6727),
        (-34.444, 1.5, 1.6968),
        (-52.939, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4844599A/example-4")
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
