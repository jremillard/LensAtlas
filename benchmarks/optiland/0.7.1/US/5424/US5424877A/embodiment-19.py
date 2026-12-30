"""Endoscope objective, 6 elements, 1 mm, f/7. Optiland 0.7.1.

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
    3: (0.0, 0.09289, -0.0013021, 9.7914e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2698, 1.7682),  # 1
    (INF, 0.0899, None),
    (4.9254, 0.1799, 1.78472),
    (0.5414, 0.2698, None),
    (INF, 1.3427, 1.788),  # 5
    (INF, 3.1177, 1.788),
    (-1.9838, 0.0899, None),
    (28.589, 1.268, 1.51633),
    (-1.446, 0.9263, 1.84666),
    (-3.6133, 0.1799, None),  # 10
    (7.2932, 0.6115, 1.78472),
    (1.5126, 1.1511, 1.85026),
    (10.125, 2.93704, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-19")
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
