"""Zoom lens, 10 elements, 28.8 to 68.501 mm, f/4.1 to 9.8. Optiland 0.7.1.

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

POSITIONS = {  # d12, d18
    1: (12.2254, 3.16294),
    2: (5.8415, 18.276748),
    3: (1.5153, 42.642701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -8.892e-06, 1.322e-07, -7.632e-10, 1.216e-12),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (21.509, 3.3, 1.67025),  # 1
        (30.282, 3.2, None),
        (-32.379, 2.0, 1.84042),
        (11.335, 8.6, 1.57501),
        (-38.801, 0.6, None),  # 5
        (24.911, 2.4, 1.6968),
        (INF, 0.5, None),
        (INF, 4.0, 1.50137),
        (-11.12, 1.3, 1.86074),
        (-16.119, 2.4, None),  # 10
        (INF, 1.2, 1.86074),
        (-118.782, d12, None),
        (-17.401, 3.3, 1.80218),
        (-12.731, 2.5, None),
        (-11.868, 1.4, 1.80384),  # 15
        (-18.0, 2.8, None),
        (-12.6, 1.3, 1.62041),
        (-77.705, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-4")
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
