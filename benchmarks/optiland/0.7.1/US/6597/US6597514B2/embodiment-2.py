"""Zoom lens, 7 elements, 28.97 to 77.22 mm, f/5.79 to 9.65. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (14.17, 5.682517),
    2: (6.38, 26.870457),
    3: (2.505, 54.954871),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.7129e-05, -5.4436e-07, 8.47e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-17.063, 1.73, 1.834),  # 1
        (-274.0156, 0.29, None),
        (40.446, 6.25, 1.51633),
        (-64.5496, 0.74, None),
        (-210.8264, 2.3, 1.52542),  # 5
        (-65.4936, 0.5, None),
        (27.0054, 4.1, 1.48749),
        (-16.5386, 1.0, None),
        (INF, d9, None),
        (-77.348, 2.8, 1.51633),  # 10
        (-23.8548, 0.35, None),
        (-58.7499, 1.4, 1.53172),
        (INF, 4.63, None),
        (-13.8173, 1.72, 1.713),
        (-467.1398, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597514B2/embodiment-2")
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
