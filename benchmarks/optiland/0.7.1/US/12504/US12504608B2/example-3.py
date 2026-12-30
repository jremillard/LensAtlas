"""Zoom lens, 8 elements, 18.45 to 43.1 mm, f/3.6 to 6.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.92  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (23.51, 1.0, 8.07, 1.2),
    2: (13.2, 1.89, 7.18, 9.06),
    3: (5.6, 2.97, 6.1, 22.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -6.01966e-05, -3.91592e-07, -1.70536e-09, 0.0, 0.0),
    14: (0.0, -0.000153655, -8.28544e-07, -1.38307e-08, 0.0, 0.0),
    15: (0.0, -4.34108e-05, -6.49568e-07, 2.61485e-09, -1.05673e-11, -9.7696e-14),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-150.623, 1.5, 1.6968),  # 1
        (16.269, 6.2, None),
        (20.011, 1.73, 1.86966),
        (23.35, d4, None),
        (70.536, 1.88, 1.497),  # 5
        (-49.791, 0.8, None),
        (12.726, 3.0, 1.43875),
        (-287.059, 3.11, None),
        (INF, 2.03, None),
        (60.291, 1.46, 1.52996),  # 10
        (-69.115, d11, None),
        (-40.276, 0.69, 1.84666),
        (57.069, d13, None),
        (-92.031, 1.8, 1.52996),
        (125.793, d15, None),  # 15
        (-49.501, 2.2, 2.001),
        (-30.472, 14.74, None),
        (INF, 1.24, 1.51633),
        (INF, 0.8, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12504608B2/example-3")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[16:-1])
print(json.dumps(out))
