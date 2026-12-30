"""Camera lens, 4 elements, 1 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.035497, 0.1416509, -5.419014, 93.63338, -361.8564),
    2: (1.712492, 3.067998, 20.97959, 334.2231, 663.659),
    4: (-12.6695, -6.880247, 28.9412, 222.9366, 1034.822),
    5: (-0.224994, 1.270864, 23.36903, -282.1096, 1424.845),
    6: (-10.204, 9.671391, -9.04655, 28.77982, -28.48722),
    7: (-0.856, -4.705132, 14.30551, -31.21113, 25.29566),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.4963, 0.2369, 1.568653),  # 1
    (1.0069, 0.10531, None),
    (INF, 0.17996, None),
    (-0.5958, 0.39086, 1.568653),
    (-0.379, 0.03277, None),  # 5
    (0.711, 0.26096, 1.508692),
    (0.4115, 0.22377, None),
    (INF, 0.11189, 1.516329),
    (INF, 0.0415679, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6795253B2/embodiment-1")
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
