"""Zoom lens, 7 elements, 39 to 112 mm, f/3.8 to 10.9. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d14
    1: (3.0, 12.58, 9.455662),
    2: (2.0, 6.64, 27.808861),
    3: (1.5, 1.57, 73.026005),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 2.853e-05, 4.169e-07, 4.076e-11),
}  # fmt: skip


def rows(d6, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (16.17, 2.27, 1.48),  # 1
        (24.388, 2.0, None),
        (-13.658, 1.8, 1.834),
        (-30.808, 0.6, None),
        (-42.028, 2.4, 1.4875),  # 5
        (-14.12, d6, None),
        (43.414, 3.16, 1.51823),
        (-9.824, 1.4, 1.804),
        (-16.762, 1.0, None),
        (INF, d10, None),  # 10
        (-40.09, 2.53, 1.58547),
        (-23.91, 4.94, None),
        (-11.593, 1.5, 1.713),
        (-98.679, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6456442B1/embodiment-3")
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
