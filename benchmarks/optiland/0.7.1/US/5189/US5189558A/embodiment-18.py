"""Zoom lens, 8 elements, 6.7 to 50.44 mm, f/1.85 to 2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d10, d15, d17
    1: (0.6, 17.862, 4.63, 5.182),
    2: (10.393, 8.069, 2.982, 6.83),
    3: (17.462, 1.0, 8.312, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 7.564e-06, 1.3214e-08, -2.3383e-10),
    12: (0.0, -0.0003491, -1.2936e-06, -1.9996e-07),
    16: (0.0, -2.2649e-05, -7.7421e-06, 2.5529e-07),
}  # fmt: skip


def rows(d4, d10, d15, d17):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (19.6985, 1.2, 1.84666),  # 1
        (13.7089, 0.09, None),
        (13.8901, 6.2, 1.6968),
        (1092.6801, d4, None),
        (46.5765, 0.9, 1.7725),  # 5
        (5.8624, 2.97, None),
        (-16.4818, 0.8, 1.60311),
        (19.2213, 0.15, None),
        (11.9035, 2.0, 1.84666),
        (61.8455, d10, None),  # 10
        (INF, 1.4, None),
        (6.74, 4.0, 1.58913),
        (-47.9719, 0.15, None),
        (13.2398, 0.8, 1.84666),
        (5.7647, d15, None),  # 15
        (10.394, 2.8, 1.58913),
        (-41.4945, d17, None),
        (INF, 1.6, 1.51633),
        (INF, 4.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.6, 1.48749),
        (INF, 1.16, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-18")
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
