"""Endoscope objective, 6 elements, 1 mm, f/6.97. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.19607, -0.012207, 0.0),
    11: (-1.8118, 0.0085868, -0.00028924, -6.2463e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2588, 1.7682),  # 1
    (2.1401, 0.4037, None),
    (2.5543, 0.207, 1.78472),
    (0.5708, 0.3106, None),
    (INF, 1.3763, 1.7725),  # 5
    (INF, 3.6971, 1.7725),
    (-2.5717, 2.027, None),
    (4.0195, 1.4966, 1.56873),
    (-2.7906, 1.1387, 1.84666),
    (INF, 0.7593, 1.56384),  # 10
    (-5.6376, 4.0229, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-12")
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
