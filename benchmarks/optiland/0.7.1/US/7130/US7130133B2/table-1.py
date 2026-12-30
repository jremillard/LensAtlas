"""Digital camera lens with three molded glass lenses, f = 4.81 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.008736287, -0.017037427, 0.01286038, -0.011864836),
    3: (0.0, -0.097374295, 0.030868786, -0.014535324, 0.0021773111),
    4: (0.0, -0.10229721, 0.26279385, -0.14958795, 0.04103175),
    5: (0.0, -0.089026993, 0.15340881, -0.064886346, 0.013833151),
    6: (0.0, -0.10201444, 0.023702697, -0.0044555483, -0.00030694477),
    7: (0.0, -0.058282397, 0.0080708413, -0.0011444392, 4.6453872e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3368858, None),  # 1
    (2.233335, 1.341358, 1.58313),
    (-4.047142, 0.3481508, None),
    (-1.448204, 0.648517, 1.68893),
    (-5.082457, 0.7580749, None),  # 5
    (3.312555, 1.535315, 1.6935),
    (3.976625, 0.5495617, None),
    (INF, 0.3164125, 1.523),
    (INF, 0.5787164, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7130133B2/table-1")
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
