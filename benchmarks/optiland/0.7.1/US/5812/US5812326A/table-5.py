"""Projection lens, 8 elements, 66.85 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.8658e-06, -1.3093e-10, 2.3823e-14, 5.0168e-18),
    2: (0.0, 1.7307e-06, -1.2268e-10, -2.2713e-14, -5.5619e-18),
    7: (0.0, -3.9016e-08, -1.0447e-10, 4.4163e-14, 2.6554e-18),
    8: (0.0, 3.1159e-06, 3.3139e-10, 6.7965e-14, 4.9343e-18),
    15: (-5.61147, 2.0853e-08, 9.0546e-11, -3.7248e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (914.26, 8.5, 1.49018),  # 1
    (1225.54, 9.68, None),
    (15824.5, 6.1, 1.65844),
    (44.083, 35.07, None),
    (74.73, 14.73, 1.62004),  # 5
    (-168.76, 32.56, None),
    (-57.497, 5.0, 1.49018),
    (-56.828, 0.4, None),
    (-73.435, 5.02, 1.80518),
    (154.37, 18.28, 1.51633),  # 10
    (-56.244, 0.3, None),
    (-381.68, 16.98, 1.62041),
    (-61.632, 109.78, None),
    (INF, 2.0, 1.49018),
    (-84.14, 8.0, None),  # 15
    (INF, 3.0, 1.51633),
    (INF, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5812326A/table-5")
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
