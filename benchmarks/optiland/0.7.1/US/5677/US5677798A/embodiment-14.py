"""Reproduction lens, 3 elements, 24.98 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.567  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.7111, -0.00060131, 7.1143e-05, -9.1216e-06, 0.0),
    5: (0.0, -0.0021766, 0.00012394, -2.8308e-05, 7.9603e-07),
    6: (0.0, -0.00061898, -5.947e-06, 6.1977e-08, -1.3935e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.727, 3.62, 1.6516),  # 1
    (-38.671, 2.12, 1.68893),
    (8.439, 0.87, None),
    (INF, 2.2, None),
    (-14.196, 4.5, 1.49176),  # 5
    (-13.536, 14.5335, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677798A/embodiment-14")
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
