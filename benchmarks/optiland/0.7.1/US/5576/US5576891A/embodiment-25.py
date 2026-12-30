"""Zoom lens, 7 elements, 39.134 to 101.783 mm, f/4.6 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (15.89, 6.9975),
    2: (7.63, 30.595683),
    3: (2.5, 68.714391),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.54784, 1.53201e-05, 6.92263e-08, 6.35961e-09, -4.0299e-11),
    10: (0.27493, -5.23876e-06, 1.82076e-08, -8.14736e-10, 3.28204e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (16.996, 1.85, 1.62004),  # 1
        (32.61, 1.75, None),
        (-18.461, 1.5, 1.883),
        (24.818, 4.2, 1.58913),
        (-22.203, 0.92, None),  # 5
        (53.254, 3.78, 1.48749),
        (-15.164, 0.5, None),
        (INF, d8, None),
        (-70.883, 3.03, 1.7859),
        (-20.945, 2.29, None),  # 10
        (-15.738, 1.5, 1.713),
        (756.482, 3.76, None),
        (-18.13, 1.8, 1.48749),
        (-50.979, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-25")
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
