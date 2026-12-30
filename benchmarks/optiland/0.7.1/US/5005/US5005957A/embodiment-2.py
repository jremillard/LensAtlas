"""Endoscope objective, 6 elements, 1 mm, f/6.08. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.20175, -0.0065172),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2305, 1.769),  # 1
    (INF, 0.1153, None),
    (2.1028, 0.2882, 1.8061),
    (0.4496, 0.2305, None),
    (INF, 0.7927, 1.8061),  # 5
    (INF, 2.2044, 1.8061),
    (-1.2922, 0.1729, None),
    (2.8519, 1.0663, 1.60311),
    (-1.0767, 0.2305, 1.84666),
    (-3.0726, 0.2882, None),  # 10
    (-0.9798, 0.3458, 1.84666),
    (-9.2888, 0.1556, None),
    (2.6974, 0.6282, 1.6516),
    (-2.6974, 1.398369, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-2")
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
