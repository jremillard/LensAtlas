"""Zoom lens, 9 elements, 35.9 to 67.7 mm, f/2.9 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (47.161, 46.151059),
    2: (19.305, 54.828177),
    3: (0.8, 65.690626),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -8.5518e-06, -5.6789e-09, -4.4326e-12, -1.6044e-14),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (69.6747, 2.15, 1.72916),  # 1
        (30.0009, 9.003, None),
        (-216.674, 1.83, 1.6583),
        (50.7501, 4.429, None),
        (49.6999, 4.3, 1.8044),  # 5
        (480.7704, d6, None),
        (60.0885, 2.0, 1.49216),
        (79.4305, 0.1, None),
        (32.5256, 5.2, 1.617),
        (-92.2789, 3.326, None),  # 10
        (50.7888, 4.005, 1.7432),
        (-50.2872, 1.3, 1.7495),
        (81.1312, 3.008, None),
        (746.4308, 1.0, 1.7552),
        (23.3372, 4.5, None),  # 15
        (-89.8587, 3.3, 1.6668),
        (-29.6676, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4711533A/embodiment-1")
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
