"""Endoscope objective, 6 elements, 1 mm, f/6.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.25518, -0.11884, 0.0),
    11: (-1.2343, 0.0032156, -0.0012975, -0.00043564),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2543, 1.7682),  # 1
    (1.9678, 0.3967, None),
    (3.1031, 0.2035, 1.78472),
    (0.6328, 0.3161, None),
    (INF, 1.5361, 1.7725),  # 5
    (INF, 3.4451, 1.7725),
    (-2.5356, 1.3888, None),
    (4.3532, 1.302, 1.51633),
    (-2.3, 0.8992, 1.80518),
    (INF, 1.2544, 1.56384),  # 10
    (-3.7375, 4.43261, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-11")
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
