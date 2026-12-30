"""Zoom lens, 5 elements, 29 to 96.5 mm, f/6 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (2.8, 13.231, 6.217),
    2: (12.789, 4.098, 36.503),
    3: (16.328, 1.861, 54.7211),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, 2.3075e-06, 1.2933e-07, -2.1329e-09, 2.1798e-11, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 4.5598e-05, -4.446e-07, 1.2017e-08, -1.5272e-10, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 8.0663e-05, 1.0308e-06, -6.5724e-09, 9.2429e-11, 0.0, 0.0, 0.0, 0.0),
    9: (-1.54974, 0.0, 3.522e-07, -3.6546e-09, -4.1734e-11, 1.3967e-12, -1.7409e-14, 7.9515e-17, -3.6689e-21),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (14.41, 3.8, 1.623),  # 1
        (-29.856, 1.03, 1.748),
        (25.5482, 2.0, None),
        (INF, d4, None),
        (-9.006, 1.362, 1.748),  # 5
        (-14.182, 0.2, None),
        (65.773, 4.37, 1.591),
        (-10.764, d8, None),
        (-12.148, 1.242, 1.554),
        (250.0, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715096A/example-1")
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
