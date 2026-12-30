"""Projection lens, 10 elements, 60.293 mm, f/4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-66.6516, -8.2194e-07, 2.79799e-10, -1.94168e-13, 1.16597e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (99.398, 3.0, 1.51825),  # 1
    (52.135, 15.0, None),
    (168.868, 10.0, 1.65222),
    (-204.627, 0.85, None),
    (116.583, 3.0, 1.68081),  # 5
    (34.618, 55.0, None),
    (-1192.442, 4.0, 1.65222),
    (-36.333, 2.0, 1.68081),
    (500.097, 52.09, None),
    (-214.689, 2.0, 1.81265),  # 10
    (133.307, 7.6, 1.51825),
    (-105.752, 1.7, None),
    (-1927.078, 5.4, 1.51825),
    (-92.932, 0.2, None),
    (277.825, 8.0, 1.51825),  # 15
    (-105.824, 165.0, None),
    (INF, 7.0, 1.49383),
    (-108.49, 8.443204, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/table-11")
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
