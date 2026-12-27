"""US7239456B2/example-5: wide-angle lens, 18 elements, 9.6 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 9.6 / 2.91

ROWS = [  # radius, thickness, index
    (60.1249, 3.0, 1.834807),  # 1
    (36.0, 10.0898, None),
    (117.2702, 5.6999, 1.60342),
    (-492.5233, 0.2, None),
    (63.621, 2.0, 1.834807),  # 5
    (23.9941, 0.03, 1.55389),
    (16.0045, 3.1212, None),
    (31.895, 1.8, 1.804),
    (15.0108, 5.1519, None),
    (26.1235, 0.03, 1.55389),  # 10
    (27.7603, 1.8, 1.804),
    (21.3064, 2.2465, None),
    (93.4386, 7.8645, 1.834807),
    (15.0138, 7.8966, 1.581439),
    (-22.8094, 1.0, None),  # 15
    (-49.2357, 5.2516, 1.834807),
    (11.1925, 3.6385, 1.688931),
    (-48.2372, 2.5, None),
    (INF, 2.5, None),  # 19: stop
    (-58.7292, 7.2984, 1.698947),  # 20
    (-9.9231, 1.2, 1.834807),
    (64.6725, 1.0, None),
    (21.0819, 4.6115, 1.583126),
    (-18.9298, 5.03444, None),
    (252.2779, 1.2, 1.800999),  # 25
    (16.3556, 7.3092, 1.49782),
    (-21.5606, 0.7, None),
    (214.8765, 5.8458, 1.49782),
    (-16.2225, 1.2, 1.800999),
    (-34.4814, 39.49978, None),  # 30
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    7: (-0.4399, -2.1219e-04, -6.2117e-05, -7.7649e-07, 2.6144e-07, 0.0, -1.0854e-09, 0.0, 2.5097e-12, 0.0, -4.3508e-16),
    10: (-98.0, 1.5638e-03, -2.2761e-05, -6.9812e-06, 1.3536e-07, 0.0, 1.6737e-09, 0.0, 8.383e-12, 0.0, -3.0489e-14),
    23: (-1.1486, -8.5063e-05, -1.4591e-05, -5.2319e-07, -8.0478e-08, 0.0, 1.6567e-09, 0.0, -1.5604e-11, 0.0, 6.4136e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7239456B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=IdealMaterial(glass) if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
