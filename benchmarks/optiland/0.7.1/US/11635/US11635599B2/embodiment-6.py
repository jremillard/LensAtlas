"""Infrared projection lens, 3 elements, 3.97 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.56401, -0.016428, 0.81745, -1.3449, -4.9451, 26.908, -44.007, 25.13),
    4: (-43.578, -0.26361, -2.9659, -0.58955, 35.679, 3.2559, -688.03, 1746.7),
    5: (-6.5526, -2.272, -5.64, 2.742, 130.62, 128.16, -3315.7, 8179.5),
    6: (-0.3082, -5.6866, 13.68, -344.58, 3367.2, -5321.7, -143230.0, 661020.0),
    7: (19.174, -0.61405, 3.1173, -56.228, 440.04, -1946.6, 4455.1, -3923.1),
    8: (-0.30185, -0.41953, 1.2036, -8.6245, 23.537, -17.879, -54.213, 90.815),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.293, None),  # 1
    (INF, -0.293, None),
    (0.926, 1.069, 1.62),
    (1.251, 0.051, None),
    (0.71, 0.352, 1.62),  # 5
    (0.328, 0.92, None),
    (-3.183, 0.499, 1.62),
    (-0.846, 0.497, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11635599B2/embodiment-6")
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
