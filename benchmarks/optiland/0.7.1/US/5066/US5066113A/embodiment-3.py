"""Projection lens, 7 elements, 171.6 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.231e-07, -2.793e-11, -7.227e-15, 9e-19),
    6: (0.0, -9.316e-08, -2.833e-11, -4.056e-15, 1e-18),
    10: (-3.0, 1.781e-07, -7.941e-12, 2.876e-16, -7e-19),
    11: (1.0, 3.784e-07, -2.058e-12, 6.466e-15, -4e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (108.163, 20.0, 1.59142),  # 1
    (173.737, 6.0, None),
    (147.609, 8.5, 1.76859),
    (98.473, 12.6, None),
    (113.0, 20.0, 1.49354),  # 5
    (136.0, 47.4, None),
    (122.785, 38.0, 1.59142),
    (-116.908, 7.0, 1.79193),
    (-185.583, 15.0, None),
    (790.0, 20.0, 1.49354),  # 10
    (800.0, 58.8, None),
    (-80.551, 7.0, 1.62409),
    (INF, 21.0, 1.4349),
    (INF, 7.0, 1.53604),
    (INF, 0.0002902995, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5066113A/embodiment-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
