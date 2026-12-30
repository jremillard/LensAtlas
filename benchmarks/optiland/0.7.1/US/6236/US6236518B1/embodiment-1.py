"""Zoom lens, 7 elements, 39 to 116 mm, f/4.9 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (11.4, 9.496637),
    2: (6.44, 25.94476),
    3: (2.0, 69.84751),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 7.247e-05, 3.573e-07, 3.002e-09),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (27.22, 2.3, 1.48498),  # 1
        (-577.678, 1.06, None),
        (-15.715, 1.5, 1.847),
        (-38.27, 3.77, None),
        (594.793, 2.62, 1.48),  # 5
        (-15.449, 0.1, None),
        (193.244, 3.26, 1.51968),
        (-10.385, 1.1, 1.804),
        (-19.977, 1.0, None),
        (INF, d10, None),  # 10
        (-101.408, 2.53, 1.58547),
        (-37.555, 4.85, None),
        (-10.106, 1.4, 1.74566),
        (-59.033, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236518B1/embodiment-1")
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
