"""US8649112B2/embodiment-5: miniature camera lens, 5 elements, 4.65 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.65 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.4181, 0.571, (1.544, 55.9)),  # 1
    (-83.3333, 0.017, None),
    (INF, 0.05, None),  # 3: stop
    (2.71028, 0.34, (1.64, 23.3)),
    (1.33961, 0.577, None),  # 5
    (-5.6564, 0.331, (1.64, 23.3)),
    (-10.1289, 0.12, None),
    (-1.14854, 0.346, (1.64, 23.3)),
    (-1.31711, 0.05, None),
    (10.3088, 1.4, (1.544, 55.9)),  # 10
    (-93.633, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.702, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.30524, 2.59181e-01, -2.76088e-01, 2.89808e-01, -2.52498e-01, 8.53859e-02, -1.74991e-02),
    2: (-10.0, -1.54415e-02, 1.93672e-02, -1.20546e-01, 1.1152e-01, 3.96427e-02, -1.28206e-01),
    4: (-1.24363, -2.52658e-02, 1.13655e-01, -5.38196e-02, -8.49315e-02, 3.94072e-01, -2.56665e-01),
    5: (-1.42346, 4.54109e-02, 9.13649e-02, 1.29658e-01, -1.15068e-01, 2.94559e-01, 1.12872e-01),
    6: (13.1823, -2.19522e-01, -1.96037e-01, 1.95241e-01, -2.03118e-01, -3.86302e-01, 0.0),
    7: (29.2271, -1.47324e-01, -5.49952e-02, 7.72542e-02, -7.75731e-02, 3.5346e-02, 0.0),
    8: (-0.300433, 2.44852e-01, 9.89886e-02, -2.39637e-01, 2.89934e-01, -1.66718e-01, 3.73374e-02),
    9: (-4.11429, -3.85084e-02, 1.56813e-01, -1.18658e-01, 6.10142e-02, -2.03578e-02, 2.75896e-03),
    10: (-0.500653, -3.64181e-02, -1.00684e-02, 9.08931e-03, -1.02833e-03, -2.09304e-04, 3.04936e-05),
    11: (-1.0, -4.97326e-02, 1.18334e-02, -5.17876e-03, 1.28709e-03, -1.92752e-04, 1.27413e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649112B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
