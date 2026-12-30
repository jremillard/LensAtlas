"""Zoom lens, 10 elements, 39 to 130 mm, f/4 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (2.61, 14.1, 9.015453),
    2: (10.0, 6.71, 30.397885),
    3: (15.08, 1.63, 70.742912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.1546e-05, 5.1059e-08, -3.494e-10, 0.0),
    14: (0.0, 4.7362e-05, 1.1196e-08, 1.1062e-09, -2.8054e-13),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-34.111, 1.39, 1.84666),  # 1
        (-44.661, 0.1, None),
        (43.033, 3.33, 1.48749),
        (-55.738, d4, None),
        (-16.794, 1.39, 1.7725),  # 5
        (19.932, 2.53, 1.80518),
        (45.311, 0.2, None),
        (21.168, 1.39, 1.69895),
        (12.359, 4.58, 1.58913),
        (-59.461, 0.2, None),  # 10
        (47.329, 3.46, 1.5924),
        (-19.305, 0.96, None),
        (INF, d13, None),
        (-139.171, 2.56, 1.58547),
        (-39.233, 4.64, None),  # 15
        (-12.929, 1.49, 1.7725),
        (109.653, 0.3, None),
        (233.843, 1.98, 1.80518),
        (-137.665, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5838500A/embodiment-4")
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
