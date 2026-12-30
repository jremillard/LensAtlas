"""Zoom projection lens, 12 elements, 15.93 to 30.69 mm, f/2.29 to 3.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d11, d22, d24
    1: (1.97, 24.62, 34.0, 0.496823),
    2: (1.97, 10.73, 42.98, 0.5007328),
    3: (1.97, 0.79, 55.44, 0.4971983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (3.03412, 3.78209e-05, -8.27873e-08, 9.99271e-10, -5.54306e-12, 1.8329e-14),
    17: (6.39423, 4.08044e-05, 5.10605e-08, -9.70511e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (66.809, 2.0, 1.8061),  # 1
        (14.423, 6.94, None),
        (-34.931, 2.16, 1.67003),
        (52.351, 3.58, 1.7552),
        (-26.816, 1.7, None),  # 5
        (-14.038, 1.4, 1.8042),
        (-38.784, 0.2, None),
        (691.36, 1.98, 1.48749),
        (-73.219, d9, None),
        (-572.822, 2.18, 1.54814),  # 10
        (-44.471, d11, None),
        (21.701, 5.76, 1.497),
        (-58.785, 0.39, None),
        (152.018, 2.0, 1.48749),
        (377.887, 5.3, None),  # 15
        (-24.53, 2.0, 1.8061),
        (-55.887, 3.99, None),
        (9402.447, 4.31, 1.58144),
        (-21.416, 0.2, None),
        (-126.625, 1.4, 1.801),  # 20
        (20.858, 6.53, 1.497),
        (-32.323, d22, None),
        (INF, 3.0, 1.48745),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548379B2/table-2")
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
