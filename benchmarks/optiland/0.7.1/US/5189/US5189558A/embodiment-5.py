"""Zoom lens, 11 elements, 6.49 to 48.9 mm, f/1.6 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d17, d21, d25
    1: (1.3, 16.536, 5.837, 3.467, 0.008775733),
    2: (10.352, 7.483, 3.797, 5.507, 0.00815302),
    3: (16.336, 1.5, 7.805, 1.5, 0.005244509),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -0.00017524, -7.0866e-06, 2.3328e-07),
}  # fmt: skip


def rows(d5, d10, d17, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (62.6591, 1.0, 1.80518),  # 1
        (25.6867, 5.2, 1.60311),
        (-88.1045, 0.15, None),
        (19.1934, 3.75, 1.60311),
        (58.7953, d5, None),  # 5
        (-157.6505, 1.1026, 1.6968),
        (7.6914, 2.0, None),
        (-13.725, 1.0, 1.6968),
        (8.3911, 2.4, 1.80518),
        (204.958, d10, None),  # 10
        (INF, 1.5, None),
        (11.4645, 4.2, 1.6968),
        (-41.1109, 0.3, None),
        (9.3876, 2.4, 1.6968),
        (28.3293, 0.4948, None),  # 15
        (-24.6734, 1.2104, 1.80518),
        (8.4053, d17, None),
        (24.2967, 2.0, 1.60311),
        (-36.3424, 0.1, None),
        (10.7865, 2.0, 1.60311),  # 20
        (70.0, d21, None),
        (INF, 5.1, 1.54771),
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-5")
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
