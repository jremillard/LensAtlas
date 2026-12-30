"""Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 1.98. Optiland 0.7.1.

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
    1: (34.403, 2.1, 10.7, 5.0, 18.01205),
    2: (16.92, 19.583, 8.235, 7.465, 18.01274),
    3: (2.0, 34.503, 10.209, 5.491, 18.01234),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00013308, -2.9752e-07, -4.7409e-08),
    10: (0.0, -8.026e-05, 4.5467e-07, -1.1358e-08),
    12: (0.0, -1.799e-05, 1.2314e-07, -3.0259e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (30.103, 1.5, 1.84666),  # 1
        (21.22, 1.3, None),
        (22.501, 5.4, 1.713),
        (159.247, d4, None),
        (-269.197, 1.2, 1.7725),  # 5
        (8.313, 4.7, None),
        (16.221, 2.2, 1.84666),
        (31.209, d8, None),
        (INF, d9, None),
        (32.838, 7.5, 1.618),  # 10
        (-9.877, 1.9, 1.84666),
        (-15.597, d12, None),
        (INF, 5.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-28")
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
