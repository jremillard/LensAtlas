"""Zoom lens, 6 elements, 23.5 to 64 mm, f/5.6 to 9.8. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12
    1: (6.97, 6.203806),
    2: (2.77, 24.328059),
    3: (1.41, 40.324515),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.0002062, -1.183e-06, 3.374e-08),
    9: (0.0, 0.0002282, -6.828e-07, 7.02e-08),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-11.836, 1.0, 1.8111),  # 1
        (-33.392, 0.2, None),
        (12.881, 3.23, 1.48749),
        (-8.344, 1.0, 1.82902),
        (-40.082, 0.99, None),  # 5
        (34.752, 2.24, 1.73077),
        (-12.414, 0.8, None),
        (INF, d8, None),
        (-98.529, 2.13, 1.58547),
        (-31.76, 3.46, None),  # 10
        (-7.143, 1.2, 1.835),
        (-35.542, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6268965B1/embodiment-3")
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
