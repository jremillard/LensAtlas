"""Projection lens, 9 elements, 20.1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (13.885892, 5.21648e-06, -3.9818e-09, 2.35195e-12, -2.44395e-16),
    2: (-0.237274, 4.99628e-06, -6.54919e-09, 6.18932e-12, -1.94218e-15),
    17: (-30.0, 4.38037e-06, -1.68442e-08, -1.56713e-12, 1.08017e-14),
    18: (30.0, 4.98639e-06, -6.74091e-09, -9.09031e-12, 1.59715e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (146.25448, 6.51, 1.49091),  # 1
    (125.88423, 0.3, None),
    (81.93874, 2.0, 1.6968),
    (33.52539, 8.41, None),
    (100.54363, 2.0, 1.61293),  # 5
    (51.76156, 0.3, None),
    (54.34585, 2.0, 1.63854),
    (36.99495, 55.0, None),
    (42.95287, 5.0, 1.80518),
    (357.98313, 0.3, None),  # 10
    (INF, 25.96, None),
    (-34.07663, 2.0, 1.80518),
    (30.20282, 12.58, 1.713),
    (-67.53304, 0.5, None),
    (50.9684, 15.0, 1.6968),  # 15
    (-71.79149, 0.3, None),
    (81.3139, 3.62, 1.49091),
    (410.23742, 6.0, None),
    (INF, 38.0, 1.5168),
    (INF, 9.149712, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973848A/embodiment-2")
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
