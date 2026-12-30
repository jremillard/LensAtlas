"""Zoom lens, 11 elements, 1 to 7.59 mm, f/2.05 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.14, 2.32, 0.73, 0.55, 0.257546),
    2: (1.48, 0.97, 0.24, 1.04, 0.2629232),
    3: (2.28, 0.18, 0.7, 0.58, 0.2456782),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.068425, -0.020137, -0.011133),
    17: (0.0, 0.026326, -0.034518, -0.059716),
    19: (0.0, 0.041081, 0.052646, -1.1098),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (6.8187, 0.1382, 1.80518),  # 1
        (2.5436, 0.553, 1.51633),
        (-49.6668, 0.023, None),
        (2.9388, 0.4147, 1.804),
        (29.1846, d5, None),  # 5
        (-12.8333, 0.0768, 1.883),
        (0.9044, 0.2611, None),
        (-1.3711, 0.0768, 1.51823),
        (1.1317, 0.2688, 1.80518),
        (-19.0808, d10, None),  # 10
        (INF, 0.15, None),
        (1.2832, 0.4762, 1.51633),
        (-12.2173, d13, None),
        (1.962, 0.0922, 1.84666),
        (0.9932, 0.023, None),  # 15
        (1.0963, 0.4608, 1.62299),
        (-4.1788, d17, None),
        (9.2166, 0.0768, 1.78472),
        (2.4326, 0.4608, None),
        (INF, 0.8602, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5299064A/example-1")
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
