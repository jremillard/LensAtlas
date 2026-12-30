"""Zoom lens, 7 elements, 39.33 to 115.8 mm, f/3.8 to 11.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (14.16, 6.995858),
    2: (6.96, 29.851895),
    3: (2.69, 69.816769),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (6.5028, -0.00011286, -9.3251e-07, 3.6782e-09, -7.382e-11, 0.0),
    9: (11.0944, 3.4281e-05, 3.3435e-07, -1.8047e-10, -1.8363e-11, 1.2456e-13),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (229.62, 1.3, 1.7283),  # 1
        (46.52, 1.0, None),
        (28.44, 2.3, 1.5254),
        (30.39, 7.04, None),
        (32.03, 1.02, 1.7859),  # 5
        (14.71, 4.72, 1.5225),
        (-14.71, 1.2, None),
        (INF, d8, None),
        (-78.84, 2.52, 1.5254),
        (-40.65, 2.98, None),  # 10
        (-23.75, 1.38, 1.4875),
        (-38.04, 4.65, None),
        (-12.61, 1.71, 1.6968),
        (-50.89, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6459536B2/example-1")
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
