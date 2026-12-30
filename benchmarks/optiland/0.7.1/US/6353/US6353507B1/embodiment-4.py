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
    1: (5.2, 10.19, 8.620158),
    2: (5.26, 4.35, 29.104427),
    3: (0.73, 2.06, 73.951254),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 7.341e-06, 7.306e-08, 0.0),
    8: (0.0, 5.051e-05, -1.98e-07, 2.653e-09),
    10: (0.0, 3.781e-05, -2.031e-07, 6.358e-09),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-19.455, 1.2, 1.77082),  # 1
        (-150.393, 1.75, 1.70294),
        (-60.304, d3, None),
        (16.257, 5.0, 1.48749),
        (-10.402, 1.5, 1.845),  # 5
        (-71.269, 0.3, None),
        (49.72, 2.83, 1.73077),
        (-18.24, 0.75, None),
        (INF, d9, None),
        (-46.596, 2.69, 1.58547),  # 10
        (-20.932, 4.74, None),
        (-10.149, 1.4, 1.7844),
        (-121.513, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353507B1/embodiment-4")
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
