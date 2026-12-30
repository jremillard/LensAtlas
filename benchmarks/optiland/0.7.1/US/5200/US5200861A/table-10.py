"""Wide-angle projection lens with even light, 35.1 mm, F/2.5. Optiland 0.7.1.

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
DISTANCE = 1088.93  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.9784e-05, 9.5956e-08, -2.4429e-09, 7.5904e-11, -6.8347e-13, 2.6622e-15),
    2: (0.0, 9.562e-05, 9.2168e-07, -1.5033e-08, 3.8714e-10, -3.5523e-12, 3.9766e-14),
    4: (0.0, -9.562e-05, -9.2168e-07, 1.5033e-08, -3.8714e-10, 3.5523e-12, -3.9766e-14),
    5: (0.0, -5.9784e-05, -9.5956e-08, 2.4429e-09, -7.5904e-11, 6.8347e-13, -2.6622e-15),
    9: (0.0, -4.6541e-06, -3.6875e-10, 1.2314e-11, -2.8312e-14, 3.0082e-17, -1.2218e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.8037, 7.0, 1.49354),  # 1
    (15.6695, 4.88, None),
    (INF, 4.9117, None),
    (-15.6695, 7.0, 1.49354),
    (-20.8037, 4.1854, None),  # 5
    (-58.7254, 2.0, 1.81265),
    (45.6125, 19.0, 1.59142),
    (-26.2048, 0.2, None),
    (55.448, 15.0, 1.49354),
    (-62.0211, 46.7889, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-10")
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
