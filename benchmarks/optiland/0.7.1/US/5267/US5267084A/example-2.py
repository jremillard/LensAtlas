"""Zoom lens, 11 elements, 36.2 to 77.2 mm, f/2.9 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d17, d21
    1: (3.5, 17.509, 8.312636),
    2: (14.032, 9.651, 20.05505),
    3: (18.789, 2.5, 40.402996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 4.2078e-05, 4.7849e-08, 2.0427e-09, -1.8664e-11),
}  # fmt: skip


def rows(d5, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 2.5, 1.78472),  # 1
        (67.225, 4.1, 1.61405),
        (237.641, 0.2, None),
        (34.228, 4.8, 1.6968),
        (407.736, d5, None),  # 5
        (-47.492, 1.1, 1.72916),
        (16.774, 1.601, None),
        (24.127, 3.5, 1.80518),
        (-95.068, 2.0, None),
        (INF, 2.0, None),  # 10
        (-149.985, 3.5, 1.58913),
        (-28.924, 1.2, None),
        (-24.694, 1.6, 1.78472),
        (34.573, 5.3, 1.61272),
        (-26.622, 0.2, None),  # 15
        (-76.103, 4.0, 1.6968),
        (-19.077, d17, None),
        (-33.416, 3.242, 1.78472),
        (-24.56, 3.839, None),
        (-25.011, 2.1, 1.72916),  # 20
        (96.031, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5267084A/example-2")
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
