"""Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.5 to 7.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d17
    1: (3.162, 7.515, 7.389937),
    2: (6.246, 4.431, 16.479713),
    3: (8.653, 2.024, 28.701837),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 4.1618e-05, 6.6939e-09, 2.3548e-09, -9.3448e-12),
}  # fmt: skip


def rows(d3, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (13.1779, 1.833, 1.80518),  # 1
        (9.9386, 3.9356, 1.48749),
        (22.3543, d3, None),
        (INF, 2.3446, None),
        (-11.2947, 1.0, 1.58913),  # 5
        (-30.8349, 1.6015, None),
        (-619.4777, 1.7692, 1.6398),
        (-19.2825, 0.9317, None),
        (35.1756, 1.0, 1.80518),
        (17.2468, 3.5688, 1.60729),  # 10
        (-23.2843, d11, None),
        (-18.5834, 2.5752, 1.6398),
        (-13.5522, 0.2, None),
        (-22.5824, 1.0, 1.7725),
        (-175.796, 4.0, None),  # 15
        (-14.8727, 1.0, 1.72916),
        (-49.727, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353159A/example-7")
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
