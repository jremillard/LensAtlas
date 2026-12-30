"""Zoom lens, 7 elements, 28.9 to 93.3 mm, f/5.8 to 12.6. Optiland 0.7.1.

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
    1: (12.10599, 6.016684),
    2: (3.28101, 44.36852),
    3: (1.5, 69.358208),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.00029093, -1.3223e-06, -6.5491e-08),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-25.6701, 2.9047, 1.7859),  # 1
        (32.1819, 0.2214, None),
        (15.6248, 5.0622, 1.48749),
        (24.181, 1.0149, None),
        (37.3964, 2.3, 1.52542),  # 5
        (57.677, 0.4985, None),
        (21.2083, 5.1775, 1.48749),
        (-10.7043, 1.0, None),
        (INF, d9, None),
        (-187.182, 3.869, 1.53172),  # 10
        (-16.6213, 0.7, None),
        (-24.4813, 1.3, 1.744),
        (300.0, 5.2716, None),
        (-11.7, 1.8, 1.744),
        (-42.0068, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510009B2/embodiment-2")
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
