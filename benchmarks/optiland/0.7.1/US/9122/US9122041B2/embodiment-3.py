"""Zoom lens, 7 elements, 4.33 to 17.36 mm, f/2.05 to 4.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (16.278, 4.541, 2.122),
    2: (3.822, 12.637, 1.916),
    3: (0.666, 20.446, 1.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (6.342814, 0.0001329494, -1.338794e-06, 4.135658e-09),
    2: (-0.382267, -4.932469e-05, 3.352504e-06, -1.314503e-07),
    3: (0.0, 3.3048e-05, 3.411151e-07, 0.0),
    6: (0.305551, -0.0003868266, 2.388153e-06, -7.704624e-07),
    7: (-3620.7644, 8.257634e-05, 3.027387e-06, -6.353223e-07),
    13: (-14.769404, 0.0003627904, -4.113933e-06, 1.422054e-08),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-38.511, 1.564, 1.85),  # 1
        (7.175, 2.458, None),
        (16.123, 1.907, 2.099),
        (40.8, d4, None),
        (INF, 0.0, None),  # 5
        (7.301, 1.436, 1.85),
        (200.0, 0.1, None),
        (8.144, 1.664, 1.836),
        (-109.835, 0.411, 1.846),
        (4.452, 0.887, None),  # 10
        (-43.761, 1.846, 1.775),
        (-14.64, d12, None),
        (14.23, 2.0, 1.619),
        (-58.568, d14, None),
        (INF, 0.3, 1.517),  # 15
        (INF, 0.3, None),
        (INF, 0.5, 1.517),
        (INF, 0.6, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9122041B2/embodiment-3")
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
