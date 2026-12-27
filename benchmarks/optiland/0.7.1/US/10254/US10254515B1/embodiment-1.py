"""US10254515B1/embodiment-1: miniature camera lens, 7 elements, 3.881 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.881 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.924, 0.245, (1.6509, 21.52)),
    (1.35, 0.097, None),
    (2.078, 0.439, (1.5352, 56.09)),
    (24.369, 0.06, None),  # 5
    (5.107, 0.454, (1.5352, 56.09)),
    (30.273, 0.528, None),
    (5.751, 0.267, (1.9229, 20.88)),
    (5.324, 0.694, None),
    (-4.268, 0.591, (1.5352, 56.09)),  # 10
    (-0.908, 0.03, None),
    (10.888, 0.444, (1.713, 53.94)),
    (2.089, 0.03, None),
    (1.58, 0.26, (1.6509, 21.52)),
    (0.891, 0.605, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.52, -4.8591e-02, 2.6673e-02, -5.514e-03, -4.0113e-02, 4.0459e-02, -8.0229e-03, -8.6676e-04),
    3: (-4.2618, -3.6007e-03, -7.3618e-03, 9.8756e-04, -8.8819e-03, -1.3901e-02, 1.2781e-02, 2.6938e-03),
    4: (-2.0985, -4.8327e-02, 2.839e-02, 4.6132e-03, -1.987e-02, -3.4143e-03, 3.7035e-03, -2.2173e-03),
    5: (0.0, -4.4139e-02, 3.9066e-02, -7.8536e-03, 1.9158e-02, -3.3624e-03, -1.1331e-02, -1.3678e-03),
    6: (0.0, -2.8846e-02, 2.6423e-02, 9.1999e-03, -3.6909e-03, -1.5107e-03, 3.9519e-04, -2.1049e-04),
    7: (0.0, -4.9765e-02, 8.8204e-03, -1.0481e-02, 4.6146e-03, 1.9704e-03, 3.0164e-04, 1.5041e-04),
    8: (0.0, -1.128e-01, 9.4871e-03, -7.7174e-03, 1.1075e-02, -1.6321e-03, -1.6413e-04, -3.6092e-05),
    9: (0.0, -1.0319e-01, 1.5195e-02, -3.0184e-03, 2.0838e-03, 1.3609e-03, -4.8503e-04, -5.0776e-05),
    10: (6.0735, -7.4164e-03, 2.0139e-02, -5.4005e-03, 4.9646e-04, 7.2514e-05, 7.8939e-05, -2.6637e-05),
    11: (-3.75, -5.525e-02, 3.5774e-02, -3.1125e-03, -4.1182e-04, 2.0027e-06, 2.8842e-05, -4.101e-06),
    12: (0.0, -2.2212e-02, 1.7261e-03, -1.668e-04, -2.0955e-05, -2.041e-05, 1.3657e-05, -1.6564e-06),
    13: (-13.891, -5.2213e-03, -3.1343e-03, 1.9985e-04, 1.5338e-05, -7.3361e-06, 3.4511e-07, 1.2941e-08),
    14: (-7.0211, -2.9514e-02, 4.5038e-04, 2.9466e-04, -4.4921e-06, -1.6767e-06, -3.8105e-07, 1.833e-08),
    15: (-4.9009, -3.5703e-02, 4.7209e-03, -2.7969e-04, 7.5402e-06, 1.0018e-06, -1.6162e-07, -4.8267e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10254515B1/embodiment-1")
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
