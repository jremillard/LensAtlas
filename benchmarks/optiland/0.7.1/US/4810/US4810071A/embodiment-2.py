"""Zoom lens, 6 elements, 10 to 25 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d6, d13
    1: (1.6, 25.147, 8.768317),
    2: (26.355, 0.4, 8.760406),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.0017969, -6.8465e-05, 2.3162e-06),
}  # fmt: skip


def rows(d4, d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (26.2661, 1.5, 1.80518),  # 1
        (19.9259, 0.24, None),
        (20.6741, 5.2, 1.49216),
        (376.1796, d4, None),
        (-50.5185, 1.4, 1.49216),  # 5
        (17.3739, d6, None),
        (7.3148, 3.0, 1.7725),
        (-45.2515, 0.8, None),
        (INF, 1.1, None),
        (-13.5104, 1.0, 1.80518),  # 10
        (12.6077, 0.88, None),
        (-7.4657, 1.6, 1.7725),
        (-4.6254, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810071A/embodiment-2")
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
