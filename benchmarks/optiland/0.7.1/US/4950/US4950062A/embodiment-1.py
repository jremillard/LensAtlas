"""Projection lens, 6 elements, 136.9 mm, f/1.3. Optiland 0.7.1.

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
    1: (-4.09552, -2.36725e-08, -1.86977e-11, -1.76004e-15, -2.26308e-19),
    2: (219.798, -4.88877e-08, -2.1316e-11, -2.61011e-16, -2.98844e-19),
    7: (3.52227, 7.98589e-08, 1.53595e-11, -6.4676e-15, 5.80399e-18),
    8: (-329.552, 3.93128e-07, 4.20446e-11, -6.53621e-15, 7.46446e-18),
    9: (-0.129981, -9.55362e-07, 3.2646e-10, -2.31463e-14, -7.77418e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (179.293, 13.0, 1.493834),  # 1
    (1145.071, 69.12, None),
    (114.744, 27.0, 1.518253),
    (-190.183, 0.65, None),
    (-259.096, 4.8, 1.624084),  # 5
    (329.668, 20.0, None),
    (129.605, 15.0, 1.493834),
    (-1238.692, 68.62, None),
    (-54.366, 5.0, 1.493834),
    (-60.0, 8.95, 1.4),  # 10
    (INF, 15.0, 1.54),
    (INF, -18.67667, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4950062A/embodiment-1")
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
