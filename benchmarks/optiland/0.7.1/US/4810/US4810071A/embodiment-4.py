"""Zoom lens, 6 elements, 10 to 30 mm, f/1.8. Optiland 0.7.1.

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
    1: (1.7, 25.566, 8.555422),
    2: (26.873, 0.4, 8.541752),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.0013282, -2.0372e-06, -9.9698e-07),
}  # fmt: skip


def rows(d4, d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (21.167, 1.5, 1.84666),  # 1
        (16.2412, 0.28, None),
        (16.9111, 4.3, 1.62041),
        (52.8897, d4, None),
        (1632.099, 1.4, 1.62041),  # 5
        (13.4075, d6, None),
        (7.3872, 3.0, 1.7725),
        (-102.5191, 1.0, None),
        (INF, 1.8511, None),
        (-8.229, 1.0, 1.84666),  # 10
        (19.1492, 0.7, None),
        (-22.7118, 1.8, 1.7725),
        (-5.7818, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810071A/embodiment-4")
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
