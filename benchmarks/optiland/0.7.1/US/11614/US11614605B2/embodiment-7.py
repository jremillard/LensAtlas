"""Infrared lens with four plastic lenses, 4 elements, 3.43 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.28529, 0.017404, -0.0023753, 0.0041821, 0.0039124, 0.00047498, -0.0026507, 0.0010737),
    2: (0.25985, 0.019343, 0.023848, -0.018802, -0.0096682, 0.031199, -0.010243, -0.00451),
    4: (56.636, -0.096725, -0.025137, -0.016071, 0.016859, -0.01204, 0.0070591, -0.025916),
    5: (-52.578, -0.040747, -0.017986, -0.041106, 0.016502, 0.0068849, -0.0070619, 0.0011693),
    6: (-127.74, 0.01321, 0.029626, -0.074482, 0.05139, -0.019515, 0.004176, -0.00042138),
    7: (-1.0673, 0.093357, -0.05117, 0.027274, -0.0075335, 0.0016643, -0.00053221, 8.4247e-05),
    8: (-25.778, -0.06756, -0.0052774, 0.0066632, 0.00054469, -0.00074001, 0.00014224, -9.2006e-06),
    9: (-7.2869, -0.022233, -0.01391, 0.0093622, -0.0027588, 0.00041883, -2.9967e-05, 7.1554e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.84, 0.926, 1.6205),  # 1
    (3.799, 0.16, None),
    (INF, 0.483, None),
    (-7.915, 0.653, 1.6205),
    (-21.203, 0.198, None),  # 5
    (-6.487, 0.67, 1.6205),
    (-1.281, 0.232, None),
    (6.827, 0.662, 1.6205),
    (1.412, 0.568, None),
    (INF, 0.3, 1.51),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11614605B2/embodiment-7")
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
