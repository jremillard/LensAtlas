"""Miniature camera lens, 3 elements, 2.39 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.102, 0.1169, -1.6129, 14.8416, -65.9129, 127.8967, -45.9958),
    2: (0.0, 0.0174, 0.3375, -5.1044, 46.3957, -158.3426, 206.4591),
    3: (-0.3382, -0.0244, -1.1042, 3.5916, -3.2853, 3.4719, -0.7922),
    4: (-1.7801, -0.1036, -0.6091, 0.924, 0.2456, -1.7606, 1.4325),
    5: (0.0, -0.291, 0.0127, 0.4628, -0.7876, 0.5803, -0.2131),
    6: (-6.8201, -0.2173, 0.1796, -0.1155, 0.0463, -0.0141, 0.0021),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.61, 0.42, 1.53),  # 1
    (96.38, 0.46, None),
    (-1.09, 0.72, 1.53),
    (-0.61, 0.06, None),
    (3.8, 0.56, 1.63),  # 5
    (0.9, 0.85, None),
    (INF, 0.3, 1.52),
    (INF, 0.08, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456760B2/table-4")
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
