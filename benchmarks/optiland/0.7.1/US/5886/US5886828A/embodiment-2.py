"""Zoom lens, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d7, d12, d21, d27
    1: (2.89, 57.0, 9.86, 29.99),
    2: (43.12, 16.77, 6.01, 33.85),
    3: (53.89, 6.0, 7.4, 32.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (-31.9542974939, -9.110618017821e-06, 7.881080822642e-08, -2.635666603128e-10, 3.838177651254e-13),
}  # fmt: skip


def rows(d7, d12, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (139.597, 3.0, 1.80518),  # 1
        (77.142, 7.97, 1.48),
        (-237.861, 0.1, None),
        (119.703, 4.0, 1.497),
        (1222.79, 0.61, None),  # 5
        (43.018, 5.0, 1.48),
        (59.733, d7, None),
        (-253.273, 0.85, 1.8288),
        (18.547, 6.0, None),
        (-32.892, 3.0, 1.58913),  # 10
        (23.227, 5.5, 1.84666),
        (-397.275, d12, None),
        (INF, 5.0, None),
        (78.596, 4.0, 1.80518),
        (268.853, 2.74, None),  # 15
        (-23.844, 3.48, 1.66885),
        (53.526, 0.1, None),
        (46.698, 6.5, 1.84666),
        (-259.334, 0.1, None),
        (37.446, 6.5, 1.58918),  # 20
        (-56.621, d21, None),
        (180.833, 0.85, 1.80518),
        (23.684, 0.85, None),
        (26.12, 6.13, 1.48),
        (-35.338, 0.1, None),  # 25
        (25.393, 4.49, 1.48),
        (1996.261, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5886828A/embodiment-2")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
