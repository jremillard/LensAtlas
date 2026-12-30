"""Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (0.92, 22.1, 13.29, 0.8, 6.41),
    2: (12.92, 10.1, 9.54, 4.55, 6.41),
    3: (21.12, 1.9, 12.58, 1.52, 6.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, -1.3404e-05, 1.2644e-06, -2.8995e-08),
    16: (-1.0, -5.6029e-05, 1.0702e-07, -5.1595e-09),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (45.832, 1.4, 1.84666),  # 1
        (27.636, 5.55, 1.497),
        (-178.876, 0.1, None),
        (25.457, 3.68, 1.72916),
        (78.187, d5, None),  # 5
        (42.092, 0.9, 1.883),
        (7.464, 2.73, None),
        (-12.922, 3.29, 1.84666),
        (-5.841, 0.9, 1.883),
        (42.578, 0.35, None),  # 10
        (23.354, 1.93, 1.64769),
        (-35.698, d12, None),
        (12.974, 2.34, 1.43426),
        (-13.742, 0.9, 1.61293),
        (-46.19, d15, None),  # 15
        (16.705, 2.25, 1.58913),
        (-37.252, 5.54, None),
        (14.26, 0.9, 1.84666),
        (6.495, 2.31, 1.51742),
        (22.563, d20, None),  # 20
        (INF, 1.7, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6982836B2/embodiment-5")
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
