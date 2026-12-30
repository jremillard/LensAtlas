"""Zoom lens, 6 elements, 38 to 102 mm, f/3.6 to 8.1. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d12
    1: (2.0, 13.97, 8.5),
    2: (7.81, 8.16, 24.62),
    3: (12.47, 3.5, 54.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.0004211486, 9.0193505e-07, 0.0),
    6: (0.0, -0.00045457599, 2.2145289e-06, 0.0),
    9: (0.0, 3.8145979e-05, -2.008477e-08, 2.7896596e-10),
}  # fmt: skip


def rows(d4, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-47.431, 1.5, 1.834),  # 1
        (-656.466, 0.2, None),
        (22.259, 3.92, 1.58913),
        (-193.075, d4, None),
        (31.683, 2.5, 1.73077),  # 5
        (12.063, 1.0, None),
        (36.333, 7.5, 1.58913),
        (-13.056, d8, None),
        (-23.0, 2.97, 1.48749),
        (-30.68, 2.94, None),  # 10
        (-14.596, 1.4, 1.56907),
        (-329.137, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5260833A/example-3")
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
