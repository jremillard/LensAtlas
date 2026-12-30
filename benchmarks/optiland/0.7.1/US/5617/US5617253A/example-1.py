"""Zoom lens, 7 elements, 39.1 to 77 mm, f/3.9 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (11.628, 9.5),
    2: (3.0, 45.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-7.4925287967, -0.0001501185854631, 9.956860394996e-07, -5.11653134843e-09),
    10: (-30.0396279671, -8.163472875418e-06, 3.327562245679e-07, -1.083694004586e-09),
}  # fmt: skip


def rows(d7, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (17.204, 2.55, 1.58913),  # 1
        (40.4, 1.21, None),
        (-18.2, 5.5, 1.744),
        (16.59, 3.05, 1.5168),
        (-16.59, 1.16, None),  # 5
        (29.8, 2.83, 1.5168),
        (-29.8, d7, None),
        (-30.69, 2.86, 1.59044),
        (-14.216, 1.31, None),
        (-25.16, 1.0, 1.49176),  # 10
        (102.5, 4.59, None),
        (-11.6, 1.8, 1.744),
        (-31.1, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5617253A/example-1")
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
