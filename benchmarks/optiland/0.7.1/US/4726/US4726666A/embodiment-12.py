"""Zoom lens, 10 elements, 28.9 to 68.25 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d20
    1: (36.73, 39.255343),
    2: (15.0, 50.942068),
    3: (0.8, 68.974415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (-4.02375, -8.33622e-08, 1.78174e-09, 1.71693e-10, -7.93662e-14, -9.55653e-14),
    20: (-3.02216, 7.23038e-07, 3.88756e-08, 3.23266e-10, -2.32983e-13, -6.93752e-14),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (50.447, 5.5, 1.65844),  # 1
        (313.607, 0.2, None),
        (135.143, 1.5, 1.834),
        (23.073, 6.6, None),
        (-5389.69, 1.4, 1.7725),  # 5
        (32.778, 4.74, None),
        (36.079, 4.0, 1.80518),
        (163.152, d8, None),
        (31.24, 3.4, 1.6968),
        (222.371, 2.3, None),  # 10
        (25.845, 3.4, 1.60311),
        (51.872, 0.2, None),
        (22.204, 3.4, 1.60311),
        (35.317, 1.0, None),
        (148.101, 4.0, 1.84666),  # 15
        (17.158, 3.0, None),
        (-96.983, 1.0, 1.834),
        (177.227, 0.2, None),
        (35.328, 3.0, 1.60717),
        (-34.737, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726666A/embodiment-12")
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
