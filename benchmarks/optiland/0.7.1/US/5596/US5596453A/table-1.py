"""Zoom lens, 9 elements, 29.019 to 81.996 mm, f/3.68 to 10.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (10.6, 8.5),
    2: (2.51, 60.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.1500887163, 3.884590714936e-05, 2.067380684665e-06, -2.026593446969e-08, 4.096659823929e-11),
    14: (0.263313887, 2.102250849514e-06, 1.033128832532e-06, 7.292045008095e-09, -2.371001846681e-10),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (23.208, 2.3, 1.56732),  # 1
        (156.5, 0.8, None),
        (-30.935, 3.5, 1.834),
        (9.811, 0.5, None),
        (15.649, 5.47, 1.69895),  # 5
        (-40.881, 0.1, None),
        (41.689, 3.46, 1.497),
        (-7.705, 2.96, 1.834),
        (-14.323, 0.1, None),
        (-40.155, 1.92, 1.5168),  # 10
        (-11.908, 1.0, None),
        (INF, d12, None),
        (-38.268, 3.15, 1.73077),
        (-15.851, 1.54, None),
        (-11.334, 1.4, 1.72),  # 15
        (-19.92, 2.4, None),
        (-11.109, 1.3, 1.713),
        (-78.834, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5596453A/table-1")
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
