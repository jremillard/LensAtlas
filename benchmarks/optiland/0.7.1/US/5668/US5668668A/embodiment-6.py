"""Zoom lens, 10 elements, 25.5 to 48.8 mm, f/4.14 to 5.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d20
    1: (30.70235, 4.4886, 46.976141),
    2: (14.23426, 12.19658, 55.736162),
    3: (0.97971, 11.98281, 69.204284),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.0813, -7.5e-06, -1.0998e-08, -9.0408e-12, -1.6277e-13),
}  # fmt: skip


def rows(d8, d11, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (208.6765, 3.0, 1.603),  # 1
        (-623.7782, 0.0548, None),
        (210.5357, 2.5, 1.603),
        (19.9725, 5.5, None),
        (42.5624, 1.2, 1.79668),  # 5
        (20.4141, 5.6, None),
        (24.8382, 4.0, 1.73038),
        (53.0935, d8, None),
        (1084.4533, 1.6, 1.67025),
        (-27.9749, 0.7, 1.79504),  # 10
        (-45.7106, d11, None),
        (INF, 0.2, None),
        (16.7266, 3.0018, 1.65128),
        (41.3336, 1.2876, None),
        (-45.91, 6.1272, 1.74),  # 15
        (22.3961, 1.769, None),
        (90.042, 3.6026, 1.51823),
        (-21.8614, 0.8623, None),
        (457.3628, 4.043, 1.58144),
        (-77.1791, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-6")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
