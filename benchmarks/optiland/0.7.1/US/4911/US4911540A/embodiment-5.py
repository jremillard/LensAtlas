"""Zoom lens, 7 elements, 10 to 20 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6, d8, d22
    1: (0.6, 0.8, 10.053, 0.226663),
    2: (5.291, 1.121, 5.042, 0.226364),
    3: (9.353, 0.8, 1.3, 0.226748),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -3.2875e-06, 8.6221e-08, -7.6538e-11),
}  # fmt: skip


def rows(d2, d6, d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (18.8561, 5.0, 1.49216),  # 1
        (-141.5073, d2, None),
        (74.6283, 0.9, 1.49216),
        (6.8432, 3.0, None),
        (-16.6636, 0.9, 1.49216),  # 5
        (14.1215, d6, None),
        (12.6485, 2.2, 1.58362),
        (INF, d8, None),
        (INF, 1.5, None),
        (10.5399, 2.4, 1.7725),  # 10
        (-17.4206, 0.25, None),
        (-9.9274, 1.6767, 1.84666),
        (9.9274, 0.7778, None),
        (19.501, 2.5, 1.85026),
        (-9.6564, 4.0, None),  # 15
        (INF, 9.4, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),  # 20
        (INF, 0.6, 1.4879),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911540A/embodiment-5")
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
