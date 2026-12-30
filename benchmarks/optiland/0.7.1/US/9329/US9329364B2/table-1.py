"""Wide-angle lens, 5 elements, 1.5886 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.079  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0717, -0.0328, -0.0035, -0.0004, 0.0004, -0.0001),
    4: (-1.5426, 0.0285, 0.0128, -0.018, 0.0055, 0.0),
    6: (0.7941, -0.0417, -0.1554, 0.279, -0.4209, 0.0),
    7: (0.1012, 0.0579, -0.0521, 0.0453, -0.0225, 0.0),
    8: (4.7773, -0.1497, -0.0224, -0.0157, 0.0214, 0.0),
    9: (-5.6588, -0.0376, 0.0031, 0.001, -0.0008, 0.0),
    10: (-2.2398, 0.0027, -0.0039, 0.0026, -0.0003, 0.0),
    11: (-1.0633, -0.0035, -0.0002, 0.0011, 0.0005, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.4485, 1.0, 1.716),  # 1
    (2.5624, 1.3482, None),
    (2.5246, 0.5, 1.534),
    (1.3272, 1.649, None),
    (INF, 1.0993, None),  # 5
    (2.5374, 1.3083, 1.534),
    (-1.2429, 0.3902, None),
    (-2.8446, 0.8, 1.642),
    (1.6747, 0.1404, None),
    (3.346, 1.9107, 1.534),  # 10
    (-1.8393, 0.1, None),
    (INF, 0.7, 1.517),
    (INF, 1.3297, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9329364B2/table-1")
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
