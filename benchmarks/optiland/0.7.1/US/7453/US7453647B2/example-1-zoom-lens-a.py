"""Zoom lens, 7 elements, 5.85 to 16.65 mm, f/2.77 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (16.2664, 4.5682, 0.983287),
    2: (11.2138, 7.1568, 0.984797),
    3: (3.6659, 18.1686, 0.992454),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-6.1687, -4.6911e-05, -1.8646e-06, 6.1417e-08, -6.2733e-10),
    15: (1.0692, 0.0010096, -8.0882e-06, 1.5737e-07, 6.9232e-09),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (71.9205, 1.95, 1.834),  # 1
        (10.8299, 2.0, None),
        (-83.3957, 0.9, 1.62041),
        (9.7238, 0.98, None),
        (10.972, 2.39, 1.75519),  # 5
        (70.2969, d6, None),
        (INF, 0.4, None),
        (20.0828, 3.0, 1.60602),
        (-14.8754, 0.1, None),
        (5.8436, 2.5, 1.72),  # 10
        (-25.0045, 1.5, 1.75519),
        (3.892, 1.14, None),
        (INF, d13, None),
        (100.0, 2.5, 1.58913),
        (-8.6501, 1.0, None),  # 15
        (INF, 2.3, 1.54437),
        (INF, 0.33, None),
        (INF, 0.6, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453647B2/example-1-zoom-lens-a")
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
