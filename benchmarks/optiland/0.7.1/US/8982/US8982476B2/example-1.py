"""Zoom lens, 13 elements, 11 to 22 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.55  # no value depends on it

POSITIONS = {  # d6, d20, d22, d24
    1: (20.48, 1.3, 7.77, 11.06),
    2: (10.13, 1.73, 7.34, 16.81),
    3: (3.0, 1.9, 7.17, 25.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.47384, 7.343e-06, -1.2623e-07, 1.8138e-09, -9.1816e-12),
}  # fmt: skip


def rows(d6, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (30.452, 2.3, 1.7725),  # 1
        (8.896, 8.59, None),
        (-64.867, 1.2, 1.7725),
        (19.876, 2.78, None),
        (25.154, 3.91, 1.738),  # 5
        (-83.477, d6, None),
        (-94.28, 1.21, 1.834),
        (-36.82, 3.5, None),
        (INF, 2.0, None),
        (12.993, 4.68, 1.51823),  # 10
        (-10.954, 0.8, 1.834),
        (19.514, 0.4, None),
        (13.843, 4.02, 1.48749),
        (-13.973, 0.15, None),
        (-63.398, 3.49, 1.76182),  # 15
        (-8.985, 0.8, 1.834),
        (-25.03, 0.15, None),
        (30.854, 5.63, 1.497),
        (-8.1, 0.8, 1.883),
        (-43.415, d20, None),  # 20
        (62.117, 0.8, 1.834),
        (16.329, d22, None),
        (50.797, 2.55, 1.48749),
        (-419.766, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8982476B2/example-1")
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
