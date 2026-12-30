"""Zoom lens, 10 elements, 39 to 145 mm, f/3.48 to 10.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d18
    1: (4.0, 17.44, 9.78),
    2: (7.74, 8.35, 38.0),
    3: (18.33, 1.67, 84.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -5.5093e-05, 7.7528e-06, -2.4075e-07, 2.7597e-09),
    11: (0.0, 2.1995e-05, 7.8032e-06, -2.4501e-07, 2.8604e-09),
    15: (-0.1312, 1.0339e-05, -7.2126e-07, 7.5599e-09, -2.9398e-11),
    17: (-0.7595, -2.0895e-05, 1.1188e-06, -9.451e-09, 2.9644e-11),
}  # fmt: skip


def rows(d5, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-64.897, 1.2, 1.834),  # 1
        (104.299, 3.6, 1.64328),
        (-56.711, 0.2, None),
        (35.515, 4.2, 1.48749),
        (-184.792, d5, None),  # 5
        (INF, 1.5, None),
        (-16.312, 1.2, 1.7725),
        (24.113, 4.0, 1.72825),
        (-35.653, 0.2, None),
        (76.534, 4.0, 1.56384),  # 10
        (-11.699, 0.8, None),
        (-10.971, 1.2, 1.78472),
        (-64.816, 4.0, 1.72916),
        (-13.244, d14, None),
        (-41.453, 3.4, 1.80518),  # 15
        (-19.11, 3.01, None),
        (-13.211, 1.8, 1.72916),
        (78.906, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5777799A/example-1")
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
