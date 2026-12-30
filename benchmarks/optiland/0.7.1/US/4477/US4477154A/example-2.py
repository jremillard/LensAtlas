"""Camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    9: (0.0, -0.003591, -9.735e-05, 7.874e-07, 1.701e-06, -1.641e-07, -1.09e-08, 2.15e-09, -1.074e-10, 1.746e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.47, 8.45, 1.62041),  # 1
    (109.35, 2.6, None),
    (-96.57, 2.32, 1.84666),
    (94.32, 4.41, None),
    (-71.61, 3.52, 1.64769),  # 5
    (-52.77, 0.42, None),
    (84.6, 5.23, 1.5927),
    (-105.52, 20.25, None),
    (-18.18, 3.48, 1.49171),
    (-30.98, 42.29572, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4477154A/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
