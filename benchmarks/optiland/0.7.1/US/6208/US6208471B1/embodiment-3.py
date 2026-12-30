"""Zoom lens, 10 elements, 46 to 78 mm, f/4 to 6.7. Optiland 0.7.1.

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

POSITIONS = {  # d14, d20
    1: (13.45, 17.68),
    2: (9.3, 28.51),
    3: (3.05, 56.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 1.267e-05, 3.698e-08, 1.141e-10),
}  # fmt: skip


def rows(d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (145.229, 2.0, 1.58695),  # 1
        (18.75, 5.07, None),
        (100.0, 3.0, 1.49),
        (-223.666, 0.1, None),
        (43.878, 2.8, 1.51434),  # 5
        (93.004, 5.36, None),
        (20.247, 3.2, 1.62195),
        (27.408, 9.39, None),
        (INF, 1.5, None),
        (35.14, 3.18, 1.51633),  # 10
        (-33.981, 1.4, 1.80518),
        (239.617, 1.0, None),
        (649.0, 2.2, 1.73077),
        (-30.65, d14, None),
        (-120.844, 4.23, 1.60188),  # 15
        (-22.059, 1.12, None),
        (-27.94, 1.6, 1.78),
        (-72.435, 4.53, None),
        (-18.321, 2.0, 1.7725),
        (-93.983, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6208471B1/embodiment-3")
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
