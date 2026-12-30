"""Zoom lens, 13 elements, 18.5 to 53.5 mm, f/3.6 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d18, d23
    1: (32.3, 2.6, 12.1, 38.163522),
    2: (9.7, 8.0, 6.7, 51.74554),
    3: (2.2, 12.2, 2.5, 67.555832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.71636e-05, 7.7696e-08, -1.73581e-10, 1.2795e-12),
}  # fmt: skip


def rows(d7, d12, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (115.45, 1.9, 1.5168),  # 1
        (15.601, 0.2, 1.55389),
        (13.3, 10.0, None),
        (-145.545, 1.5, 1.62299),
        (39.812, 1.1, None),  # 5
        (28.306, 3.1, 1.78472),
        (67.883, d7, None),
        (29.022, 0.9, 1.84666),
        (16.347, 4.3, 1.51823),
        (-31.176, 0.1, None),  # 10
        (23.44, 1.8, 1.5168),
        (59.408, d12, None),
        (INF, 2.9, None),
        (-36.2, 2.8, 1.85026),
        (-11.078, 0.8, 1.804),  # 15
        (114.994, 3.0, None),
        (-68.0, 1.4, 1.48749),
        (INF, d18, None),
        (-125.598, 3.2, 1.51742),
        (-20.199, 0.1, None),  # 20
        (72.314, 5.3, 1.48749),
        (-16.608, 1.3, 1.85026),
        (-44.265, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9519155B2/example-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
