"""US10422931B2/embodiment-1: miniature camera lens, 3 elements, 2.1 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 900.0
STOP = 1
EPD = 2.1 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.078, None),  # 1: stop
    (0.969, 0.406, (1.544, 55.9)),
    (-167.316, 0.229, None),
    (-0.78, 0.227, (1.639, 23.5)),
    (-1.066, 0.374, None),  # 5
    (1.396, 0.62, (1.544, 55.9)),
    (1.102, 0.276, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.323, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.1028, 8.3392e-01, 1.9691e-01, -2.1077e+01, 4.2214e+01, 2.054e+02, -7.9441e+02, 0.0),
    3: (90.0, -6.0359e-01, -1.5656e+00, -7.0711e+00, 5.1671e+01, -9.4328e+01, -1.9406e+01, 0.0),
    4: (0.088878, -1.1915e+00, 2.6178e+00, 1.5845e+01, 7.7122e+01, -5.7258e+02, 8.1201e+02, 0.0),
    5: (-6.233, -1.6556e+00, 5.6157e+00, 2.9542e+00, -5.4672e+01, 4.246e+02, -1.2395e+03, 1.1644e+03),
    6: (-19.346, -6.2824e-01, 8.5107e-01, -1.0146e+00, 1.3831e+00, -1.5704e+00, 9.8206e-01, -2.3734e-01),
    7: (-6.5948, -3.7701e-01, 3.8514e-01, -3.0104e-01, 1.3138e-01, -2.2044e-02, -4.7008e-03, 1.5685e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10422931B2/embodiment-1")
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
