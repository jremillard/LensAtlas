"""Projection television lens with plastic aspheres, 13.06 mm F/3, embodiment 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.65  # no value depends on it
DISTANCE = 635.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (93.10387, 2.044687e-05, -2.458899e-08, 3.178228e-11, -1.567616e-14, -4.721763e-19, 4.565291e-21),
    2: (99.98684, 1.834117e-05, -2.535183e-08, 3.541249e-11, -2.374629e-14, 6.133367e-19, 3.367383e-21),
    17: (-32.15951, 1.809774e-05, -8.305159e-08, -1.415711e-10, 2.892582e-13, -7.282812e-16, -1.749714e-19),
    18: (-57.91904, 3.210501e-05, -5.833339e-08, -1.429583e-10, 3.49421e-13, -3.386451e-16, -2.418731e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1390.67, 4.185881, 1.489992),  # 1
    (805.1359, 0.2918614, None),
    (62.0464, 2.839725, 1.788),
    (22.24512, 19.59418, None),
    (-129.6011, 12.99994, 1.72825),  # 5
    (-699.6454, 7.187816, None),
    (84.56022, 2.861461, 1.713),
    (39.86477, 26.90172, None),
    (39.24201, 1.500029, 1.76182),
    (-205.7601, 5.74705, None),  # 10
    (INF, 18.18225, None),
    (-26.56824, 3.932377, 1.84666),
    (27.55332, 5.010506, 1.734),
    (-52.04682, 0.2502205, None),
    (34.51878, 13.00213, 1.66672),  # 15
    (-46.2861, 0.5637651, None),
    (83.21754, 1.492744, 1.489992),
    (201.1324, 5.0, None),
    (INF, 32.5, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.75, 1.471693),
    (INF, 1.795323, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-11")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
