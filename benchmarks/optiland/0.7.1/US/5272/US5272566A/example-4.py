"""Zoom lens, 8 elements, 36 to 102 mm, f/3.5 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.058, 15.165, 6.999057),
    2: (15.742, 7.573, 23.75027),
    3: (22.005, 2.0, 52.836016),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 5.6732e-05, -6.5198e-08, 2.9621e-09, -1.7515e-11),
    15: (0.0, -1.8266e-05, 6.1242e-08, 1.2954e-10, 1.2953e-13),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (25.569, 1.5, 1.80518),  # 1
        (19.3512, 0.15, None),
        (18.4521, 3.2, 1.6968),
        (37.8665, d4, None),
        (-20.8416, 1.2013, 1.8044),  # 5
        (24.1083, 2.2, 1.84666),
        (-168.4099, 1.0, None),
        (INF, 1.9091, None),
        (17.1643, 2.195, 1.80518),
        (10.0237, 6.141, 1.617),  # 10
        (-21.3724, d11, None),
        (-20.9178, 3.0, 1.84666),
        (-15.4328, 2.0, None),
        (-14.1016, 1.4, 1.6968),
        (140.2045, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272566A/example-4")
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
