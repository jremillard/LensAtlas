"""Zoom lens, 6 elements, 6.25 to 17.19 mm, f/2.9 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d10
    1: (16.96, 6.44),
    2: (10.8, 8.93),
    3: (3.25, 17.34),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.375999, 2.4508838e-05, 0.0010295678, -0.00021404924, -1.0032605e-05, 7.7873474e-06, 1.772572e-07, -2.53584e-07, 2.025085e-08),
    2: (0.1871898, -0.00013637633, 0.0012262327, -0.00039829346, 1.3298525e-05, 8.0117067e-06, 3.0152659e-07, -2.401798e-07, -9.0939892e-09),
    9: (-1.0756257, 0.0, 0.00027158589, 0.0, -7.1240365e-05, 0.0, -8.6191785e-06, 0.0, -2.9501283e-08),
    10: (-4.3388315, 0.0, 0.0035778934, 0.0, -4.5225427e-05, 0.0, -6.2148798e-06, 0.0, -2.3872097e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (189.3226, 1.1, 1.80348),  # 1
        (6.1555, 2.49, None),
        (8.9423, 2.3, 1.92286),
        (14.5373, d4, None),
        (INF, 0.51, None),  # 5
        (5.9927, 3.21, 1.72),
        (-5.9927, 0.56, 1.6727),
        (7.8606, 0.5, None),
        (5.959, 1.6, 1.50842),
        (7.8215, d10, None),  # 10
        (105.0026, 1.88, 1.50842),
        (-18.0101, 3.66, None),
        (INF, 1.05, 1.5168),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7164539B2/embodiment-1-lens-table-3")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
