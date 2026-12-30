"""Zoom lens, 8 elements, 10 to 27 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d14, d16
    1: (28.80009, 19.72964, 0.999946),
    2: (14.29588, 25.82014, 0.99991),
    3: (1.40325, 40.43735, 0.999777),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-0.9625, 2.2189e-05, 1.4059e-05, 0.0, -2.767e-07, 0.0, 1.8788e-09, 0.0, -2.5691e-11),
}  # fmt: skip


def rows(d5, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (110.3844, 1.2, 1.7725),  # 1
        (10.6, 0.12, 1.55389),
        (7.778, 8.4137, None),
        (21.8009, 2.0, 1.86074),
        (41.449, d5, None),  # 5
        (21.7685, 2.2, 1.497),
        (-77.462, 2.4786, None),
        (INF, 1.2, None),
        (14.5431, 4.0, 1.5168),
        (-16.1757, 3.1, 1.7725),  # 10
        (28.0, 2.0, None),
        (28.0, 0.8, 1.834),
        (8.9802, 4.0, 1.5168),
        (-16.4808, d14, None),
        (INF, 3.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477427B2/example-2")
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
