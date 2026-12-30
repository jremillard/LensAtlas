"""Zoom lens, 5 elements, 9 to 18.03 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d4, d5, d11
    1: (33.629, 1.497, 6.813, 13.525874),
    2: (13.948, 7.644, 4.985, 15.353677),
    3: (2.334, 14.712, 2.65, 17.688559),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -6.2631e-06, -1.9157e-06, 3.7725e-08),
}  # fmt: skip


def rows(d2, d4, d5, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (47.4524, 1.0, 1.6968),  # 1
        (15.857, d2, None),
        (27.9744, 2.2977, 1.72916),
        (-254.0406, d4, None),
        (INF, d5, None),  # 5
        (19.3522, 1.5, 1.7725),
        (-20.0595, 0.8, None),
        (-10.019, 1.0, 1.7847),
        (16.9956, 1.0024, None),
        (53.6906, 2.069, 1.8044),  # 10
        (-10.4714, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999007A/embodiment-7")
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
