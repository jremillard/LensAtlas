"""US10852514B2/embodiment-6: miniature camera lens, 5 elements, 3.56 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.56 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.284, None),  # 1: stop
    (1.414, 0.576, (1.545, 56.1)),
    (4.749, 0.053, None),
    (4.901, 0.22, (1.669, 19.4)),
    (2.808, 0.185, None),  # 5
    (INF, 0.132, None),
    (389.016, 0.496, (1.544, 56)),
    (-38.57, 0.336, None),
    (17.01, 0.412, (1.544, 56)),
    (-2.709, 0.908, None),  # 10
    (-2.354, 0.392, (1.534, 55.9)),
    (3.3, 0.25, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.123, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.092, 1.3172e-01, -1.5949e-04, -1.1438e-01, 2.6223e-01, -2.4497e-01, 7.108e-02, 0.0, 0.0, 0.0),
    3: (-9.428, -3.1032e-01, 6.0209e-01, -2.3073e-01, -1.0508e+00, 1.7022e+00, -8.2404e-01, 0.0, 0.0, 0.0),
    4: (-52.731, -3.0555e-01, 6.8298e-01, 2.4003e-01, -2.6527e+00, 3.6649e+00, -1.6642e+00, 0.0, 0.0, 0.0),
    5: (-1.3762, -1.0792e-01, 3.9371e-01, 3.8739e-01, -2.4161e+00, 3.5746e+00, -1.757e+00, 0.0, 0.0, 0.0),
    7: (0.0, -1.6354e-01, -3.1366e-02, 5.4903e-01, -1.6367e+00, 1.8573e+00, -6.579e-01, -1.6949e-01, 0.0, 0.0),
    8: (0.0, -1.9172e-01, 8.7678e-02, -1.5347e-01, 6.2609e-02, 1.1701e-01, -1.896e-01, 8.1219e-02, 0.0, 0.0),
    9: (0.0, -6.8286e-02, -1.541e-01, 4.7276e-01, -1.1225e+00, 1.5153e+00, -1.218e+00, 5.7652e-01, -1.4568e-01, 1.4936e-02),
    10: (-15.109, -5.9684e-02, -5.3927e-02, 2.2627e-01, -4.3969e-01, 4.4583e-01, -2.4442e-01, 7.4106e-02, -1.1753e-02, 7.6271e-04),
    11: (-0.99463, -1.5489e-01, 9.2418e-02, -4.307e-02, 2.4821e-02, -9.8148e-03, 2.2727e-03, -3.0325e-04, 2.1788e-05, -6.5546e-07),
    12: (0.0, -1.4685e-01, 7.467e-02, -3.4447e-02, 1.1841e-02, -2.8183e-03, 4.2951e-04, -3.8701e-05, 1.8266e-06, -3.3489e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852514B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
