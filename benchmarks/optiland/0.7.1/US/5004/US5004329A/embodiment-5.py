"""Zoom lens, 12 elements, 36.2 to 101.3 mm, f/4.65 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d22
    1: (1.6, 11.1, 6.989249),
    2: (9.544, 5.089, 21.828541),
    3: (13.314, 0.8, 48.023699),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-2.0755, -1.3021e-05, -4.7845e-08),
    16: (-10.9593, -5.4791e-06, 2.3528e-07),
}  # fmt: skip


def rows(d5, d15, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (24.9075, 1.0, 1.834),  # 1
        (13.1805, 3.2, 1.6516),
        (19.47, 0.15, None),
        (15.0759, 3.4, 1.60311),
        (54.0081, d5, None),  # 5
        (-18.6984, 0.8, 1.7725),
        (39.6705, 1.4897, None),
        (40.0788, 2.0, 1.84666),
        (-42.6066, 1.0, None),
        (INF, 1.0, None),  # 10
        (29.3745, 2.4, 1.60311),
        (-23.3151, 0.5556, None),
        (-18.2602, 0.8, 1.78472),
        (48.918, 2.4, 1.60311),
        (-14.1669, d15, None),  # 15
        (-28.5254, 1.0, 1.7725),
        (186.1573, 3.2, 1.80518),
        (-29.4093, 2.2, None),
        (-14.9628, 1.0, 1.7725),
        (-20.8945, 1.4, None),  # 20
        (-15.7447, 1.0, 1.7725),
        (-47.4969, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5004329A/embodiment-5")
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
