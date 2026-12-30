"""Wide-angle projection lens with even light, 49.3 mm, F/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1020.049  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.9714e-06, 1.2362e-07, -1.3554e-09, 5.6254e-12, -1.024e-14, 7.0558e-18),
    2: (0.0, 4.5123e-06, 2.083e-07, -4.5701e-09, 3.0666e-11, -8.7266e-14, 9.2155e-17),
    4: (0.0, 9.7013e-06, -4.1735e-07, 4.7807e-09, -3.1622e-11, 1.0137e-13, -1.3253e-16),
    5: (0.0, -3.0672e-06, -1.2914e-07, 1.37e-09, -7.6464e-12, 1.9872e-14, -2.1095e-17),
    6: (0.0, -3.1484e-06, 3.3506e-09, -2.8481e-12, 1.4208e-15, -3.5832e-19, 3.1941e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.2062, 5.5, 1.49378),  # 1
    (20.3715, 25.63, None),
    (INF, 31.4413, None),
    (-17.0763, 5.5, 1.49378),
    (-19.1565, 13.2978, None),  # 5
    (147.0498, 25.0, 1.8393),
    (-68.6781, 66.1807, None),
    (INF, 7.5, 1.52458),
    (INF, -0.0535, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-15")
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
