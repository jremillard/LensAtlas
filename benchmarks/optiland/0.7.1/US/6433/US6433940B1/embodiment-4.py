"""Zoom lens, 11 elements, 39.319 to 193.303 mm, f/4.96 to 14.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d20
    1: (3.67904, 12.35828, 8.28699),
    2: (12.48341, 5.7833, 30.87775),
    3: (20.98, 0.5, 86.83828),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.0859, 7.1654e-05, 2.9034e-07, -2.2409e-09, -1.9366e-10),
    14: (-5.2953, 3.2462e-05, 1.2152e-07, -1.8474e-09, 1.7629e-11),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-36.3477, 1.2, 1.84666),  # 1
        (-54.715, 0.2, None),
        (25.5347, 2.4505, 1.497),
        (-127.2069, d4, None),
        (INF, 2.0, None),  # 5
        (-16.7002, 1.0, 1.7725),
        (8.7781, 3.3498, 1.69895),
        (-72.9099, 0.2, None),
        (29.3486, 3.1237, 1.58913),
        (-19.2291, 0.7122, None),  # 10
        (-27.2785, 1.0, 1.80518),
        (26.3908, 3.63, 1.6968),
        (-14.785, d13, None),
        (-39.6276, 0.25, 1.53416),
        (-49.3489, 1.3, 1.7725),  # 15
        (44.1627, 0.1, None),
        (33.3027, 3.559, 1.80518),
        (-189.4038, 4.5556, None),
        (-14.572, 1.5, 1.6968),
        (-317.8457, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433940B1/embodiment-4")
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
