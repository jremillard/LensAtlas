"""Wide-angle lens with low distortion, 8 elements, 6.031 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -8.3394108e-05, 9.7863401e-08, -1.8734545e-10),
    2: (-0.709, -3.9636432e-05, -1.3310784e-06, -1.0978353e-08),
    13: (0.0, 0.00071872384, 9.0672693e-06, 0.0),
    14: (-0.0176, 0.00088963655, 1.3829828e-05, 2.1285903e-07),
    15: (0.0, -0.00082144529, 5.384005e-06, 0.0),
    16: (0.0, -0.0012938119, 1.5619045e-05, -1.2720579e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.347, 2.06, 1.689),  # 1
    (6.533, 6.735, None),
    (INF, 1.545, 1.593),
    (10.056, 5.272, None),
    (44.988, 5.394, 1.697),  # 5
    (-44.988, 0.206, None),
    (12.488, 3.644, 1.713),
    (INF, 6.125, None),
    (INF, 0.101, None),
    (31.556, 4.0, 1.593),  # 10
    (-4.532, 0.824, 1.728),
    (-16.829, 4.322, None),
    (-8.789, 1.718, 1.535),
    (-7.183, 0.206, None),
    (12.824, 2.936, 1.535),  # 15
    (16.539, 0.523, None),
    (INF, 0.523, 1.517),
    (INF, 2.06, None),
    (INF, 0.824, 1.517),
    (INF, 0.448, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10495856B2/table-22")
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
