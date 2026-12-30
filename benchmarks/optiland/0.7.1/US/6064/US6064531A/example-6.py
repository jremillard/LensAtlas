"""Zoom lens, 5 elements, 29.223 to 54.89 mm, f/4.662 to 7.267. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d10
    1: (2.03957, 9.72064, 9.072483),
    2: (9.72583, 2.0, 31.245951),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00017671, 1.5098e-06, -1.7252e-08, 5.2783e-10),
    9: (0.0, 0.00010284, 6.463e-07, -9.5925e-09, 4.9389e-11),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (12.4541, 2.6, 1.72916),  # 1
        (26.5305, 1.6368, 1.84666),
        (16.0072, d3, None),
        (INF, 2.0883, None),
        (-6.4805, 1.3249, 1.58423),  # 5
        (-9.2467, 0.1, None),
        (244.8718, 3.5, 1.52542),
        (-9.0513, d8, None),
        (-13.3998, 1.9, 1.52542),
        (231.7527, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-6")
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
