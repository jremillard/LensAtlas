"""Zoom lens, 6 elements, 39.001 to 78 mm, f/3.84 to 7.68. Optiland 0.7.1.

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

POSITIONS = {  # d8, d12
    1: (14.0363, 10.581633),
    2: (7.5383, 27.268662),
    3: (2.8683, 51.250786),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 2.326e-05, 4.102e-07, 3.652e-09, 3.18e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (16.583, 2.2, 1.72),  # 1
        (32.92, 1.7, None),
        (-16.653, 1.3, 1.744),
        (14.589, 5.0, 1.5186),
        (-17.054, 0.3, None),  # 5
        (50.065, 2.2, 1.51835),
        (-21.143, 1.2, None),
        (INF, d8, None),
        (-38.606, 2.9, 1.81474),
        (-21.052, 3.7, None),  # 10
        (-11.437, 1.4, 1.7335),
        (-75.218, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760958A/embodiment-2")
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
