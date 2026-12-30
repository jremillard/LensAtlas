"""Zoom lens, 12 elements, 29 to 101.28 mm, f/3.6 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (2.17, 11.31, 5.97, 39.49333),
    2: (13.72, 6.22, 2.99, 51.528348),
    3: (29.34, 1.23, 1.12, 63.800742),
}

ASPHERES = {  # surface: K, A4, A6, A8
    23: (-1.0, -4.473e-05, -7.789e-08, -4.705e-10),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (181.068, 1.8, 1.84666),  # 1
        (73.44, 6.24, 1.60311),
        (-433.656, 0.1, None),
        (39.851, 5.24, 1.6968),
        (89.403, d5, None),  # 5
        (69.608, 1.5, 1.83481),
        (13.032, 5.13, None),
        (-27.206, 1.3, 1.804),
        (158.134, 0.1, None),
        (29.311, 4.44, 1.78472),  # 10
        (-26.184, 0.31, None),
        (-22.684, 1.3, 1.804),
        (244.295, d13, None),
        (INF, 1.0, None),
        (43.881, 3.5, 1.51633),  # 15
        (-43.881, 0.1, None),
        (24.503, 3.67, 1.6228),
        (-175.614, 1.11, None),
        (-33.785, 1.5, 1.84666),
        (1708.459, d20, None),  # 20
        (47.77, 4.17, 1.48749),
        (-26.961, 4.95, None),
        (-1000.0, 2.0, 1.6393),
        (51.517, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6487023B2/embodiment-2")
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
