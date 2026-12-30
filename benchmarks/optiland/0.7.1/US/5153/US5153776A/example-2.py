"""Zoom lens, 11 elements, 28.81 to 102.93 mm, f/2.88 to 8.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d23
    1: (28.5, 12.77, 6.5),
    2: (19.45, 4.95, 32.15),
    3: (1.5, 2.7, 64.84),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 1.972e-05, 1.227e-08, 1.3245e-09),
}  # fmt: skip


def rows(d6, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (55.502, 1.8, 1.7725),  # 1
        (35.208, 12.66, None),
        (-58.027, 1.4, 1.72916),
        (-1402.14, 0.43, None),
        (144.15, 3.31, 1.78472),  # 5
        (-342.728, d6, None),
        (32.964, 2.23, 1.49831),
        (96.707, 0.09, None),
        (20.343, 3.33, 1.50137),
        (130.602, 3.25, None),  # 10
        (-25.793, 1.2, 1.80518),
        (372.173, 1.0, None),
        (410.989, 4.0, 1.50137),
        (-24.801, 0.2, None),
        (78.978, 3.8, 1.53172),  # 15
        (-36.188, 0.5, None),
        (INF, d17, None),
        (-26.112, 3.02, 1.69895),
        (-16.544, 2.3, None),
        (-18.568, 1.5, 1.7725),  # 20
        (-32.31, 3.63, None),
        (-14.514, 1.7, 1.7725),
        (-48.465, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5153776A/example-2")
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
