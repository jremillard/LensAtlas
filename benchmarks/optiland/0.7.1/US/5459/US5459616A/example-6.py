"""Zoom lens, 6 elements, 39.33 to 67.55 mm, f/4.66 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (12.2917, 9.425078),
    2: (6.997, 22.434875),
    3: (3.0, 39.302659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.5548, 0.00012563, 3.0301e-07, -1.4315e-08, 7.8487e-10),
    10: (3.2708, 0.00010494, 2.5702e-07, 1.9256e-08, -1.7429e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (18.0512, 2.012, 1.6968),  # 1
        (28.1604, 1.891, None),
        (-28.0804, 1.2, 1.834),
        (59.6799, 3.924, None),
        (15.3885, 3.862, 1.56873),  # 5
        (-20.5545, 0.2, None),
        (-28.359, 2.007, 1.49241),
        (-40.7578, 0.8, None),
        (INF, d9, None),
        (-25.616, 2.5, 1.49241),  # 10
        (-19.6677, 5.753, None),
        (-9.5, 1.6, 1.72916),
        (-20.9617, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5459616A/example-6")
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
