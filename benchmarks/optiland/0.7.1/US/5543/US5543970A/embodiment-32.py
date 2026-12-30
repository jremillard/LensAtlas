"""Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 2.27. Optiland 0.7.1.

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
    1: (29.349, 1.0, 8.0, 5.0, 17.82638),
    2: (13.89, 20.709, 5.04, 7.96, 17.82757),
    3: (2.0, 36.349, 7.388, 5.612, 17.82764),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -9.383e-07, -1.1284e-08, 1.8424e-11),
    8: (0.0, -9.2331e-05, -4.0727e-07, -1.0797e-08),
    10: (0.0, -6.1542e-05, 2.8449e-07, -7.8189e-09),
    12: (0.0, -1.1282e-05, 7.0271e-08, -2.714e-09),
}  # fmt: skip


def rows(d4, d8, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (32.558, 1.5, 1.84666),  # 1
        (22.054, 1.4, None),
        (21.879, 4.6, 1.713),
        (382.0, d4, None),
        (-82.021, 1.2, 1.7725),  # 5
        (8.701, 4.1, None),
        (211.334, 2.2, 1.84666),
        (-42.941, d8, None),
        (INF, d9, None),
        (28.615, 7.1, 1.618),  # 10
        (-10.797, 1.4, 1.84666),
        (-17.007, d12, None),
        (INF, 5.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5543970A/embodiment-32")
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
