"""Zoom lens, 11 elements, 28.93 to 78.01 mm, f/4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.1, 10.93, 8.65),
    2: (10.56, 5.47, 26.34),
    3: (17.74, 2.47, 47.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -6.1321151e-05, -8.0587532e-08, 1.1442522e-09),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-67.0, 1.5, 1.834),  # 1
        (30.838, 3.07, None),
        (36.307, 5.55, 1.6968),
        (-42.624, 0.1, None),
        (113.155, 2.17, 1.6968),  # 5
        (-350.252, d6, None),
        (-20.717, 1.2, 1.83481),
        (14.347, 3.53, 1.80518),
        (-150.908, 2.22, None),
        (16.212, 6.7, 1.48749),  # 10
        (-11.34, 1.35, 1.80518),
        (-44.813, 0.39, None),
        (-333.341, 2.3, 1.73077),
        (-16.566, d14, None),
        (-69.168, 3.4, 1.80518),  # 15
        (-22.389, 1.9, None),
        (-29.098, 1.3, 1.834),
        (-428.437, 3.53, None),
        (-13.204, 1.4, 1.79952),
        (-90.458, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5033832A/example-5")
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
