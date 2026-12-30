"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d21
    1: (31.7472, 3.0903, 9.7979, 38.49979),
    2: (8.6014, 7.7851, 5.1106, 51.28371),
    3: (1.1, 11.3819, 1.5, 65.74118),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.00718e-05, 1.56467e-08, -4.55652e-11, 9.30745e-14),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (74.981, 1.0, 1.51823),  # 1
        (18.9515, 0.15, 1.55389),
        (17.0398, 8.0792, None),
        (-93.0897, 1.0, 1.51633),
        (30.6538, 5.3426, None),  # 5
        (43.2507, 2.5593, 1.717362),
        (133.4367, d7, None),
        (92.6644, 2.5, 1.51823),
        (-36.667, 0.1, None),
        (19.6861, 3.5, 1.51823),  # 10
        (-37.9326, 1.0, 1.74077),
        (129.7648, d12, None),
        (INF, 1.923, None),
        (-42.8152, 3.0, 1.80518),
        (-13.8958, 1.0, 1.7725),  # 15
        (40.6606, d16, None),
        (-101.5211, 2.4781, 1.51633),
        (-19.8792, 0.1, None),
        (74.2885, 4.4863, 1.51633),
        (-15.6848, 1.0, 1.80518),  # 20
        (-37.5298, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7333273B2/example-2")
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
