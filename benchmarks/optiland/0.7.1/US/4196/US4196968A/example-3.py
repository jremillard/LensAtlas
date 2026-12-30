"""Zoom lens, 9 elements, 1 to 1.46 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d18
    1: (0.6516, 1.499371),
    2: (0.3739, 1.673304),
    3: (0.128, 1.897908),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.0634163, 0.10939, 0.470527, -5.122549),
}  # fmt: skip


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (2.9645, 0.1546, 1.58913),  # 1
        (12.7739, 0.0041, None),
        (2.0214, 0.0488, 1.8061),
        (0.6757, 0.3091, None),
        (14.6011, 0.0529, 1.6779),  # 5
        (1.1185, 0.1737, None),
        (1.0523, 0.1114, 1.80518),
        (2.1592, d8, None),
        (1.735, 0.3063, 1.8061),
        (-8.4074, 0.0549, None),  # 10
        (0.8439, 0.1041, 1.79952),
        (3.3875, 0.0927, None),
        (-2.3504, 0.1594, 1.84666),
        (0.8386, 0.0732, None),
        (-9.5985, 0.0915, 1.51633),  # 15
        (-1.1917, 0.0041, None),
        (30.7196, 0.1301, 1.51633),
        (-0.9926, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4196968A/example-3")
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
