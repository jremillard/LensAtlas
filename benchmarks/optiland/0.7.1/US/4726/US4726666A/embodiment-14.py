"""Zoom lens for a 35 mm camera, 8 elements, 36.01 to 68.3 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (31.5, 38.69),
    2: (13.5, 46.75),
    3: (0.8, 57.53),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    13: (-7.08017, 2.3722e-06, 4.95365e-07, 2.42526e-07, 5.175e-08, 7.69999e-09, 8.54876e-10, 5.79117e-11, -3.03218e-12, -2.09939e-12),
    14: (-14.7504, 1.55122e-05, 4.61279e-06, 6.24686e-07, 6.60123e-08, 5.75887e-09, 3.97177e-10, 1.78704e-11, 7.01305e-14, -1.28603e-15),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (92.036, 1.5, 1.70154),  # 1
        (25.402, 2.8, None),
        (46.287, 1.4, 1.7725),
        (30.496, 4.9, None),
        (28.093, 2.9, 1.80518),  # 5
        (45.282, d6, None),
        (17.776, 4.8, 1.60311),
        (227.43, 2.4, None),
        (17.171, 3.2, 1.51823),
        (45.402, 1.0, None),  # 10
        (-568.314, 2.6, 1.80518),
        (16.588, 3.2, None),
        (-21.963, 1.5, 1.492),
        (-25.079, 0.2, None),
        (24.608, 2.0, 1.68893),  # 15
        (70.462, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-14")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
