"""Zoom lens, 10 elements, 5.3 to 30.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d17
    1: (1.0, 14.76, 3.967, 3.439, 3.0),
    2: (10.52, 5.24, 1.71, 5.698, 3.0),
    3: (13.16, 2.6, 2.688, 4.719, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.9e-07, -1.38e-08, 5.91e-11, 0.0),
    7: (0.0, -0.00017, 4.43e-05, -5.7e-06, 3.1e-07),
    12: (0.0, 0.00039, -2.95e-06, 1.14e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d12, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (30.58, 1.0, 1.80518),  # 1
        (17.11, 4.92, 1.5168),
        (-104.81, 0.25, None),
        (13.61, 2.83, 1.492),
        (31.98, d5, None),  # 5
        (38.13, 1.3, 1.492),
        (4.455, 2.96, None),
        (-9.18, 0.7, 1.72342),
        (5.56, 2.42, 1.84666),
        (237.4, d10, None),  # 10
        (9.88, 2.26, 1.492),
        (-25.07, d12, None),
        (13.27, 0.7, 1.84666),
        (5.89, 3.2, 1.58913),
        (-15.62, d15, None),  # 15
        (INF, 4.6, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424869A/embodiment-2")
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
