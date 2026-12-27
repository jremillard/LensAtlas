"""US11249282B2/embodiment-8: miniature camera lens, 7 elements, 4.27 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.27 / 1.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.479, None),  # 1: stop
    (1.771, 0.678, (1.545, 56.1)),
    (7.588, 0.03, None),
    (3.418, 0.23, (1.669, 19.5)),
    (2.295, 0.295, None),  # 5
    (INF, 0.038, None),
    (10.707, 0.396, (1.544, 56)),
    (86.893, 0.202, None),
    (11.847, 0.28, (1.669, 19.5)),
    (7.042, 0.304, None),  # 10
    (47.295, 0.346, (1.572, 37)),
    (2.152, 0.089, None),
    (1.821, 0.609, (1.555, 46.8)),
    (-1.762, 0.309, None),
    (-5.24, 0.36, (1.544, 56)),  # 15
    (1.553, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.445, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.095328, 3.8837e-03, -2.6223e-03, 1.6224e-02, -2.7688e-02, 2.0389e-02, -6.3839e-03, 0.0, 0.0),
    3: (30.473, -8.665e-02, 1.6094e-01, -1.8607e-01, 1.1238e-01, -3.4999e-02, 3.0001e-03, 0.0, 0.0),
    4: (0.85497, -1.2593e-01, 1.8754e-01, -1.805e-01, 1.0492e-01, -2.6518e-02, 2.2748e-03, 0.0, 0.0),
    5: (-0.33036, -5.4143e-02, 3.6796e-02, 1.7242e-02, -3.8304e-02, 2.6105e-02, 0.0, 0.0, 0.0),
    7: (24.426, -2.6529e-02, -3.5184e-02, 8.0182e-02, -1.5115e-01, 1.1791e-01, -3.3064e-02, 0.0, 0.0),
    8: (-99.0, -4.7692e-02, -7.8156e-02, 1.9847e-01, -2.8537e-01, 1.9166e-01, -5.2583e-02, 0.0, 0.0),
    9: (-26.602, -1.2568e-01, -1.0137e-01, 1.3674e-01, -1.0219e-01, 2.3637e-02, 0.0, 0.0, 0.0),
    10: (-34.027, -7.4631e-02, -5.5778e-02, 6.3191e-02, -5.5284e-02, 4.2053e-02, -2.4448e-02, 6.4884e-03, 0.0),
    11: (-6.4346, -2.046e-01, 3.8278e-01, -4.8447e-01, 3.5896e-01, -1.5535e-01, 3.5245e-02, -3.161e-03, 0.0),
    12: (-20.845, -3.2665e-01, 2.8425e-01, -2.399e-01, 1.3651e-01, -4.2652e-02, 6.779e-03, -4.3787e-04, 0.0),
    13: (-8.0679, -8.0916e-02, 9.4129e-02, -9.9779e-02, 3.842e-02, -5.9381e-03, 2.6406e-04, 9.3447e-06, 0.0),
    14: (-9.7889, 8.6047e-02, 2.9627e-02, -9.636e-02, 5.7098e-02, -1.6084e-02, 2.408e-03, -1.831e-04, 5.4766e-06),
    15: (0.21071, -1.2467e-01, -1.8894e-02, 5.8871e-02, -2.579e-02, 5.4968e-03, -6.4585e-04, 4.0271e-05, -1.0452e-06),
    16: (-9.0308, -1.2503e-01, 5.9659e-02, -2.0091e-02, 4.845e-03, -8.4247e-04, 9.5397e-05, -6.0052e-06, 1.5691e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11249282B2/embodiment-8")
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
