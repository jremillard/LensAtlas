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
DISTANCE = 868.0783  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.6425e-05, 1.1426e-07, -3.4005e-09, 9.5787e-11, -8.2815e-13, 2.809e-15),
    2: (0.0, 4.5128e-05, 2.2813e-07, -3.6849e-08, 1.098e-10, 9.6187e-12, -7.574e-14),
    4: (0.0, -4.5128e-05, -2.2913e-07, 3.6849e-08, -1.098e-10, -9.6187e-12, 7.754e-14),
    5: (0.0, -4.6425e-05, -1.1426e-07, 3.4005e-09, -9.5787e-11, 8.2815e-13, -2.809e-15),
    11: (0.0, -4.7487e-06, 4.276e-09, -5.3235e-13, -1.1185e-14, 1.9094e-17, -9.65e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.6797, 7.0, 1.49354),  # 1
    (12.7917, 6.48, None),
    (INF, 3.5079, None),
    (-12.7917, 7.0, 1.49354),
    (-19.6797, 0.5, None),  # 5
    (-140.8208, 6.0, 1.74795),
    (-30.3776, 10.2111, None),
    (-353.9825, 2.0, 1.81265),
    (34.1227, 19.0, 1.51872),
    (-44.2173, 0.2, None),  # 10
    (52.4065, 14.0, 1.49354),
    (-75.7172, 37.032, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-11")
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
