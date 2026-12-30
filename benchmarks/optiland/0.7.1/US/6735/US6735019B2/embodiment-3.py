"""Eyepiece, 7 elements, 19.98 to 7.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.39  # no value depends on it

POSITIONS = {  # d2, d5, d10, d12
    1: (10.12, 12.89, 23.79, 8.0),
    2: (6.72, 25.3, 14.78, 8.0),
    3: (4.6, 41.0, 1.2, 15.0),
}

ASPHERES = {  # surface: K, A8
    2: (0.0, 7.7e-10),
}  # fmt: skip


def rows(d2, d5, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (75.852, 3.8, 1.49176),  # 1
        (-45.871, d2, None),
        (-14.159, 3.54, 1.85026),
        (-9.482, 1.65, 1.51454),
        (15.17, d5, None),  # 5
        (-767.478, 2.0, 1.84666),
        (20.227, 12.3, 1.72916),
        (-24.412, 0.5, None),
        (37.926, 6.2, 1.6968),
        (-126.42, d10, None),  # 10
        (22.116, 3.16, 1.51633),
        (39.569, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6735019B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^2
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
