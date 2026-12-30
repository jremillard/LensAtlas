"""Miniature camera lens, 3 elements, 2.25 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-19.422, 1.1708, -6.394, 30.929, -125.41, 334.24, -517.55, 336.48),
    2: (71.461, -0.26386, -1.546, 24.915, -272.4, 1556.2, -4484.8, 5134.9),
    4: (0.88254, -0.434, 2.9404, -21.44, 159.4, -620.45, 1353.5, -1336.0),
    5: (-21.236, -1.9134, 8.8152, -34.941, 109.78, -217.57, 250.71, -127.83),
    6: (-4.2382, -0.67362, 0.50868, 0.11691, -0.49, 0.3452, -0.094615, 0.0072669),
    7: (-1.4632, -1.081, 1.4832, -1.5239, 1.0849, -0.49808, 0.12788, -0.013492),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.22155, 0.438, 1.5441),  # 1
    (-19.97764, 0.01, None),
    (INF, 0.368, None),
    (-1.0058, 0.426, 1.6398),
    (-1.40181, 0.321, None),  # 5
    (0.76022, 0.344, 1.5441),
    (0.71509, 0.255, None),
    (INF, 0.21, 1.5168),
    (INF, 0.53, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10422978B2/table-1")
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
