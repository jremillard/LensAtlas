"""Miniature camera lens, 5 elements, 2.84 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1962, -0.05936, -0.2967, 1.136, -3.4, -2.52, 31.75, -81.76, 87.58, -0.3189),
    3: (-366900000000.0, -0.0985, -0.7823, 3.099, -7.382, -7.639, 12.51, 99.01, -34.85, -352.1),
    4: (-1868.0, -0.5257, 0.3589, -4.386, 0.7285, 10.59, -11.41, -92.09, 37.84, -326.8),
    5: (-92820000000.0, 0.03676, -0.1773, -0.003752, 0.0842, 0.09014, -0.0147, -0.1278, -0.1076, 0.1781),
    6: (-1.168, 0.1459, -0.02791, 0.002716, 0.001118, 0.0002922, -0.000261, 0.0, 0.0, 0.0),
    9: (-10000000.0, 0.1325, -0.2063, 0.13, -0.02509, -0.005353, 0.0009766, 0.0004486, 5.168e-05, -3.817e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.956564479, 0.35, 1.48749),  # 1
    (-5.485715072, 0.658758, 1.80518),
    (-49.16122067, 0.283661, None),
    (-9.825402727, 0.541499, 1.80518),
    (20.86618697, 0.777696, None),  # 5
    (-1.361484527, 0.05, 1.5737),
    (INF, 0.3, 1.48749),
    (INF, 0.13, 1.5737),
    (-3.606013582, 0.077602, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8000037B2/table-21")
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
