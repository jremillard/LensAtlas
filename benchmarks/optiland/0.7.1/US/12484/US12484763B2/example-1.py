"""Endoscope objective, 10 elements, 1.441 mm, f/3.486. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 0.072  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.8038, 0.00075461, 0.00056034, -0.00018566),
    2: (-0.1138, 0.0025141, -0.00072518, 0.0045926),
    6: (0.0, 0.0, 0.0, 0.06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.9142, 0.4, 1.81093),  # 1
    (1.0606, 0.84, None),
    (-18.377, 0.5, 2.00912),
    (2.634, 1.2, 1.85504),
    (-8.532, 0.547, None),  # 5
    (INF, 0.35, 1.65425),
    (-35.645, 0.72, None),
    (INF, 0.4, 2.00912),
    (9.972, 0.78, 1.80642),
    (-3.375, 0.08, None),  # 10
    (24.688, 0.9, 1.73234),
    (-2.782, 0.53, 1.93429),
    (-5.625, 0.35, None),
    (INF, 0.4, 1.47311),
    (INF, 0.679, None),  # 15
    (3.375, 1.3, 1.73234),
    (-3.375, 0.35, 2.00912),
    (8.042, 0.856, None),
    (INF, 0.5, 1.51825),
    (INF, 0.36, 1.507),  # 20
    (INF, 0.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12484763B2/example-1")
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
