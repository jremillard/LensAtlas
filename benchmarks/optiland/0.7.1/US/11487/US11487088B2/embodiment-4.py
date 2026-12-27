"""US11487088B2/embodiment-4: wide-angle lens, 7 elements, 5.06 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.06 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.9056, 0.385, (1.545, 56.1)),  # 1
    (3.9948, 0.22, None),
    (INF, 0.134, None),  # 3: stop
    (8.9127, 0.779, (1.545, 56.1)),
    (-4.621, -0.104, None),  # 5
    (INF, 0.134, None),
    (6.6684, 0.277, (1.686, 18.4)),
    (3.3518, 0.625, None),
    (4.4642, 0.28, (1.686, 18.4)),
    (4.7103, 0.441, None),  # 10
    (-5.023, 0.495, (1.566, 37.4)),
    (19.133, 0.075, None),
    (3.9738, 1.064, (1.544, 56)),
    (-1.6968, 0.233, None),
    (12.8572, 0.664, (1.534, 55.9)),  # 15
    (1.2347, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.312, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.254285, -1.28148395e-02, -1.07854779e-02, 8.08358847e-03, -7.04462152e-03, 2.52436214e-03, -2.36114887e-04, 0.0, 0.0, 0.0),
    2: (6.38697, -3.48467207e-02, -4.80846265e-03, -7.03713412e-03, 2.58070339e-03, 2.71944024e-04, -1.59084441e-04, 0.0, 0.0, 0.0),
    4: (11.102, -2.20301247e-02, -8.28419254e-03, 4.91975601e-03, -2.53712997e-03, 1.54156706e-03, -1.08972534e-04, 0.0, 0.0, 0.0),
    5: (0.0, 9.30442705e-03, -2.8672056e-02, 1.26749402e-02, -7.29849658e-04, -1.7227209e-03, 6.40727153e-04, -5.22604313e-05, 0.0, 0.0),
    7: (0.0, -1.48280881e-02, 2.15997075e-02, -4.24799529e-02, 4.19955127e-02, -2.49484531e-02, 7.98120934e-03, -1.07473715e-03, 0.0, 0.0),
    8: (0.0, -4.51700515e-02, 4.8255e-02, -5.09345078e-02, 3.44599651e-02, -1.54767169e-02, 3.98443854e-03, -4.54526761e-04, 0.0, 0.0),
    9: (-71.437, 1.63705208e-02, -2.69547723e-02, -3.54166423e-02, 6.81489937e-02, -5.23859097e-02, 2.11255721e-02, -4.37419617e-03, 3.58747951e-04, 0.0),
    10: (0.0, -4.82795272e-02, 4.68422299e-02, -8.441444e-02, 8.02667576e-02, -4.54851654e-02, 1.55740833e-02, -3.11035623e-03, 3.17320881e-04, -1.11063492e-05),
    11: (0.0, 2.17854039e-02, -3.14207116e-02, 2.95464449e-02, -2.77372505e-02, 1.94326152e-02, -8.2440743e-03, 1.98951131e-03, -2.51459797e-04, 1.29140519e-05),
    12: (0.0, 1.74444849e-03, -5.50614697e-02, 1.86008483e-02, -2.44211479e-04, -1.56743432e-03, 5.2072307e-04, -7.20380745e-05, 3.69604057e-06, 0.0),
    13: (0.0, 1.80094084e-02, -2.62397657e-02, 1.18740423e-02, -3.34968352e-03, 5.29709139e-04, -4.51335642e-05, 1.9172151e-06, -3.1145548e-08, 0.0),
    14: (-6.9974, -1.87473909e-02, 4.45425714e-02, -1.80869139e-02, 3.52376889e-03, -3.82156492e-04, 2.2692021e-05, -5.84724818e-07, -3.29605167e-09, 3.39201715e-10),
    15: (0.0, -6.0358806e-02, 6.26707284e-03, 1.51116568e-03, -4.51609964e-04, 5.04326471e-05, -2.92976989e-06, 8.78528387e-08, -1.07539537e-09, 0.0),
    16: (-4.32277, -3.91639079e-02, 1.11788257e-02, -2.24434146e-03, 3.05305364e-04, -2.75141052e-05, 1.5985975e-06, -5.72459397e-08, 1.14622778e-09, -9.79947679e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487088B2/embodiment-4")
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
