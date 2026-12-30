"""Zoom lens, 10 elements, 6.69 to 50.5 mm, f/1.4 to 2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d22
    1: (1.0, 13.486, 2.2, 1.0, 0.100054),
    2: (9.366, 7.604, 7.086, 1.996, 0.099908),
    3: (13.745, 1.0, 14.686, 1.0, 0.099093),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00014419, -8.3553e-07, 7.2844e-10),
    17: (0.0, -0.00023971, -8.3744e-07, -4.5542e-08),
}  # fmt: skip


def rows(d5, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (60.5085, 1.0, 1.78472),  # 1
        (22.1594, 5.7, 1.6223),
        (-56.4987, 0.15, None),
        (21.949, 3.3, 1.60311),
        (66.4458, d5, None),  # 5
        (-227.5863, 0.9, 1.713),
        (10.3888, 2.3, None),
        (-10.4469, 0.8, 1.713),
        (8.6473, 2.7, 1.84666),
        (50.5924, d10, None),  # 10
        (INF, 1.5, None),
        (10.5146, 4.4, 1.713),
        (-39.3761, 0.2, None),
        (10.3692, 3.984, 1.713),
        (-54.1837, 0.9867, 1.78472),  # 15
        (5.3437, d16, None),
        (8.4466, 4.7, 1.48749),
        (-17.4389, d18, None),
        (INF, 5.1, 1.54771),
        (INF, 1.21, None),  # 20
        (INF, 0.6, 1.48749),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5285317A/example-1")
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
