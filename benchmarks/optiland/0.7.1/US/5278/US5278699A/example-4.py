"""Zoom lens, 9 elements, 39.1 to 102 mm, f/4.2 to 8.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d12, d16
    1: (3.11, 12.9, 11.283998),
    2: (7.55, 7.59, 25.437506),
    3: (11.56, 2.81, 53.187098),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 6.30085e-05, -5.16754e-08, 1.05593e-09),
    13: (-1.0, 8.0292056e-05, -1.0800984e-08, 4.0301527e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-32.662, 1.3, 1.84666),  # 1
        (-50.643, 0.2, None),
        (23.873, 3.23, 1.51112),
        (-66.642, d4, None),
        (-17.642, 1.4, 1.83481),  # 5
        (17.642, 2.18, 1.72825),
        (-290.344, 0.2, None),
        (35.405, 1.5, 1.60342),
        (9.464, 3.51, 1.62299),
        (-217.61, 0.2, None),  # 10
        (53.188, 2.93, 1.58913),
        (-17.646, d12, None),
        (-65.727, 2.67, 1.58547),
        (-26.395, 2.61, None),
        (-10.955, 1.5, 1.6968),  # 15
        (-768.581, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5278699A/example-4")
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
