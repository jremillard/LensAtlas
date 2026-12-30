"""Camera lens, 11 elements, 0.71645 mm, f/3.6623. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.036  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-4.6518, 0.35553, -0.37848, 0.41948, -0.31048, 0.106),
    5: (0.0, -0.11803, -0.038081, 0.0, 0.0, 0.0),
    6: (0.0, -0.10644, -0.041513, 0.0, 0.0, 0.0),
    19: (0.0, -0.025373, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 0.020486, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.25, 1.883),  # 1
    (1.049, 0.9609, None),
    (INF, 0.25, 1.834),
    (2.9201, 0.39, None),
    (1.8022, 0.4386, 1.497),  # 5
    (2.4247, 1.03852, None),
    (INF, 1.0, 1.494),
    (INF, 0.2338, None),
    (INF, 0.1, None),
    (1.8323, 0.6035, 1.76182),  # 10
    (-1.3953, 0.3644, 1.816),
    (1.8982, 0.273, None),
    (2.5712, 0.7054, 1.497),
    (-1.361, 0.25, 1.80518),
    (-3.7471, 0.1, None),  # 15
    (3.6004, 0.6856, 1.43875),
    (-2.5684, 0.25, 1.80518),
    (INF, 0.1, None),
    (3.5622, 0.8149, 1.43875),
    (-2.03, 0.65, None),  # 20
    (INF, 0.2, 1.51633),
    (INF, 0.18, None),
    (INF, 4.3, 1.63854),
    (INF, 0.35, 1.51633),
    (INF, 0.0518, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12117602B2/table-17")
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
