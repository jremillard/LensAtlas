"""US8717687B2/embodiment-3: miniature camera lens, 5 elements, 2.83 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.83 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.74874, 0.587, (1.544, 55.9)),
    (-39.1422, 0.171, None),
    (-84.7458, 0.23, (1.64, 23.3)),
    (2.5216, 0.151, None),  # 5
    (2.92082, 0.504, (1.544, 55.9)),
    (-66.3872, 0.298, None),
    (-3.5375, 0.547, (1.544, 55.9)),
    (-0.70513, -0.4, None),
    (INF, 0.45, None),  # 10
    (-7.2519, 0.585, (1.544, 55.9)),
    (0.82145, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.227, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.604815, -3.82623e-02, 1.26531e-01, -5.11512e-01, 7.25463e-01, -4.01449e-01, -1.04086e-01, 8.36022e-04),
    3: (-1.0, -4.20449e-02, -1.51059e-01, 1.93053e-01, -5.40516e-01, 7.46197e-01, -8.59676e-01, 4.67095e-01),
    4: (-99.0, -2.35141e-01, 1.47309e-01, -4.73436e-01, 8.7969e-01, -1.40112e+00, 9.04333e-01, 4.48389e-03),
    5: (-10.0577, -1.69189e-01, 2.29841e-01, -3.24452e-01, 2.00923e-01, -5.16096e-02, -5.30956e-02, 3.82126e-02),
    6: (-59.1408, 1.14714e-01, -2.69397e-01, 2.00987e-01, -2.78277e-02, -7.98312e-02, -8.39974e-03, 2.02454e-02),
    7: (-1.0, -1.87705e-01, 4.67567e-01, -7.96146e-01, 5.12053e-01, -1.15537e-02, -1.98649e-01, 8.54029e-02),
    8: (3.08574, -3.13909e-01, 6.07777e-01, -5.36256e-01, 1.85898e-01, -4.80814e-02, -1.39128e-02, 1.05122e-02),
    9: (-3.30078, -2.34513e-01, 2.35025e-01, -3.21869e-02, -3.98502e-02, 7.80305e-03, 1.79917e-03, 0.0),
    11: (-1.0, 9.37372e-03, -8.06616e-02, 4.7452e-02, -1.47005e-02, 3.07384e-03, -8.67422e-04, 1.52991e-03),
    12: (-5.74694, -8.52106e-02, 3.82691e-02, -1.37404e-02, 2.58645e-03, -2.9626e-04, 1.77974e-05, 2.50982e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-3")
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
