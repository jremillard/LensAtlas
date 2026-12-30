"""Zoom lens, 7 elements, 29 to 112 mm, f/5.2 to 12. Optiland 0.7.1.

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

POSITIONS = {  # d3, d9, d13
    1: (4.38, 10.46, 8.333436),
    2: (4.38, 4.59, 28.550642),
    3: (0.55, 2.05, 74.605672),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.282e-06, 6.651e-08, 0.0),
    8: (0.0, 5.77e-05, -1.493e-07, 1.853e-09),
    10: (0.0, 4.728e-05, -1.333e-07, 5.892e-09),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-18.886, 1.2, 1.77),  # 1
        (-123.486, 1.75, 1.70719),
        (-60.439, d3, None),
        (16.324, 5.18, 1.48749),
        (-10.533, 1.5, 1.84493),  # 5
        (-69.448, 0.32, None),
        (48.921, 2.83, 1.73077),
        (-18.149, 0.75, None),
        (INF, d9, None),
        (-47.122, 2.69, 1.58547),  # 10
        (-21.031, 4.69, None),
        (-10.077, 1.4, 1.78912),
        (-104.909, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353507B1/embodiment-2")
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
