"""Zoom lens, 6 elements, 74.7 to 142 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (8.9516, 0.9779, 77.5306),
    2: (31.7698, 0.1, 59.5279),
    3: (44.2687, 7.283, 42.3667),
    4: (51.0, 17.9537, 25.9293),
    5: (54.6467, 29.398, 10.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.5239e-07, 1.94218e-11, 2.1561e-13, -1.7571e-16),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (42.8622, 4.4467, 1.676808),  # 1
        (-708.8428, 0.5862, None),
        (35.4807, 3.1865, 1.709598),
        (25.1107, d4, None),
        (-20.0291, 6.3603, 1.75163),  # 5
        (1734.7302, 2.4873, None),
        (-432.9913, 8.7024, 1.565048),
        (-35.7122, 0.1, None),
        (-78.9883, 8.6282, 1.48749),
        (-32.4309, d10, None),  # 10
        (179.6767, 5.6195, 1.602739),
        (-151.5641, d12, None),
        (INF, 240.0, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7382552B2/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
