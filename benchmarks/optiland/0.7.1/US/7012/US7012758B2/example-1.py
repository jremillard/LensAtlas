"""Wide-angle projection lens for a mirror chip, 7.14 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.91849, -1.8745e-05, -3.11319e-08, -1.43978e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (51.9847, 2.3, 1.6031),  # 1
    (23.1831, 7.181, None),
    (35.3281, 1.7, 1.6584),
    (19.171, 5.3787, None),
    (23.4029, 2.5, 1.5305),  # 5
    (11.1985, 58.0287, None),
    (55.0592, 1.9967, 1.7174),
    (-400.164, 0.21, None),
    (26.546, 2.1067, 1.62),
    (72.4371, 8.8028, None),  # 10
    (INF, 6.4253, None),
    (-33.1924, 1.0, 1.8061),
    (16.5257, 4.1274, 1.4875),
    (-21.2661, 8.7953, None),
    (157.223, 1.0, 1.8061),  # 15
    (19.1645, 6.7542, 1.4875),
    (-33.5845, 0.2, None),
    (27.1227, 6.714, 1.4875),
    (-31.0917, 2.0083, None),
    (INF, 21.41, 1.5168),  # 20
    (INF, 3.5, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-1")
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
