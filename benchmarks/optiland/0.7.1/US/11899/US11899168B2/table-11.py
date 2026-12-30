"""Miniature camera lens, 3 elements, 4.19 mm, f/2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.5642, 0.0105, -0.104, 0.166, -1.21, 3.27, -5.78, 5.56, -2.11, -0.0063),
    2: (16.881, -0.411, 0.623, -13.9, 86.7, -280.0, 541.0, -639.0, 426.0, -124.0),
    3: (74.5134, -0.166, 1.09, -15.6, 96.1, -309.0, 592.0, -686.0, 446.0, -126.0),
    4: (-91.7235, 0.184, 0.158, -0.923, 9.66, -31.4, 45.5, -20.7, -13.5, 12.2),
    5: (68.6809, -1.31, 8.46, -50.6, 184.0, -421.0, 605.0, -532.0, 261.0, -54.6),
    6: (-98.8112, 0.509, -2.85, 6.53, -9.22, 8.3, -4.74, 1.65, -0.317, 0.0254),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.4148, 0.5736, 1.55),  # 1
    (3.7127, 0.0671, None),
    (7.4779, 0.23, 1.65),
    (15.7206, 1.827, None),
    (9.2538, 0.3397, 1.54),  # 5
    (1.2502, 0.3063, None),
    (INF, 0.21, 1.52),
    (INF, 0.3451, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11899168B2/table-11")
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
