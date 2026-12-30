"""Zoom lens, 12 elements, 102.5 to 291.7 mm, f/4.6 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d18, d23
    1: (4.021, 30.59, 25.014, 36.899779),
    2: (56.158, 1.971, 0.992, 86.333583),
}

ASPHERES = {  # surface: K, A4, A6
    9: (0.0, -4.4877e-06, -9.2231e-09),
    10: (0.0, -2.8259e-06, -7.5299e-09),
}  # fmt: skip


def rows(d6, d11, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (145.908, 2.0, 1.6815),  # 1
        (70.684, 0.1, None),
        (70.684, 7.8, 1.4931),
        (-373.18, 0.2, None),
        (63.681, 4.98, 1.4931),  # 5
        (331.659, d6, None),
        (-56.449, 2.317, 1.71736),
        (-33.333, 1.0, 1.713),
        (44.535, 2.95, None),
        (53.342, 3.0, 1.762),  # 10
        (-238.454, d11, None),
        (INF, 1.8, None),
        (84.751, 1.7, 1.84666),
        (32.181, 3.06, None),
        (56.838, 3.6, 1.5168),  # 15
        (-115.075, 0.5, None),
        (39.665, 4.8, 1.5168),
        (-51.703, d18, None),
        (479.917, 1.7, 1.7545),
        (30.939, 1.95, None),  # 20
        (-295.373, 3.6, 1.67339),
        (-22.081, 1.7, 1.7545),
        (-2291.843, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973836A/embodiment-1")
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
print(json.dumps(out))
