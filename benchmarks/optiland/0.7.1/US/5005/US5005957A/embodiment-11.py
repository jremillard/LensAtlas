"""Endoscope objective, 6 elements, 1 mm, f/6.051. Optiland 0.7.1.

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
    3: (0.0, 0.19848, 3.9318e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1726, 1.769),  # 1
    (INF, 0.1151, None),
    (2.455, 0.2877, 1.8061),
    (0.4488, 0.2301, None),
    (INF, 0.9394, 1.8061),  # 5
    (INF, 2.0525, 1.8061),
    (-1.29, 0.1726, None),
    (3.7635, 1.1507, 1.60311),
    (-1.0598, 0.2301, 1.84666),
    (-1.935, 0.4603, None),  # 10
    (-0.6904, 0.3452, 1.78472),
    (INF, 0.725, 1.6968),
    (-1.1438, 1.396614, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-11")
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
