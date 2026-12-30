"""Zoom lens, 6 elements, 52.5 to 9.25 mm, f/2.16 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d12, d14
    1: (30.12, 1.4, 6.0, 5.0, 18.165366),
    2: (14.347, 17.262, 3.877, 7.123, 18.081301),
    3: (2.0, 29.61, 6.466, 4.534, 18.081187),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00010702, -2.6884e-07, -1.7875e-08),
    10: (0.0, -9.1114e-05, 5.109e-07, -1.7076e-08),
    12: (0.0, -1.3492e-05, 2.8455e-08, -3.891e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (27.437, 1.5, 1.84666),  # 1
        (19.743, 1.4, None),
        (21.031, 5.0, 1.713),
        (156.109, d4, None),
        (-70.747, 1.2, 1.7725),  # 5
        (8.458, 3.7, None),
        (73.425, 1.9, 1.84666),
        (-71.836, d8, None),
        (INF, d9, None),
        (30.966, 7.1, 1.618),  # 10
        (-9.323, 1.5, 1.84666),
        (-14.46, d12, None),
        (INF, 5.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-27")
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
