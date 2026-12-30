"""Zoom projection lens, 11 elements, 17 to 14.4 mm, f/2.36 to 2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.72  # no value depends on it

POSITIONS = {  # d6, d14, d20, d24
    1: (6.79, 5.52, 2.333, 9.066312),
    2: (9.287, 3.505, 1.852, 9.060622),
    3: (12.702, 1.641, 0.3, 9.05491),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.45671, 2.4115e-06, -7.9813e-09, 2.2204e-11, -2.4829e-14),
}  # fmt: skip


def rows(d6, d14, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (55.374, 3.0, 1.5168),  # 1
        (30.942, 0.3, None),
        (26.713, 4.0, 1.5251),
        (17.0, 14.311, None),
        (74.182, 2.0, 1.5168),  # 5
        (21.581, d6, None),
        (30.234, 6.28, 1.7552),
        (-1479.115, 0.3, None),
        (19.976, 6.27, 1.62041),
        (10.521, 10.236, None),  # 10
        (INF, 1.365, None),
        (41.66, 3.0, 1.7552),
        (22.664, 7.954, 1.5168),
        (-15.965, d14, None),
        (-23.144, 2.0, 1.7552),  # 15
        (49.157, 2.101, None),
        (-122.961, 4.639, 1.62041),
        (-28.986, 1.011, None),
        (78.746, 6.936, 1.62041),
        (-56.38, d20, None),  # 20
        (60.759, 7.653, 1.717),
        (-82.634, 2.0, None),
        (INF, 21.0, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6545817B2/example-5")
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
