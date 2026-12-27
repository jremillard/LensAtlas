"""US9874720B2/embodiment-6: miniature camera lens, 5 elements, 3.95 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.95 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.346, None),  # 1: stop
    (1.426, 0.579, (1.544, 55.9)),
    (15.353, 0.047, None),
    (-19.744, 0.23, (1.639, 23.5)),
    (5.253, 0.328, None),  # 5
    (-76.767, 0.277, (1.639, 23.5)),
    (-79.794, 0.49, None),
    (2.769, 0.309, (1.639, 23.5)),
    (2.143, 0.39, None),
    (1.678, 0.784, (1.535, 55.7)),  # 10
    (1.467, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.446, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.3333, 2.099e-01, -9.1657e-02, -6.0971e-02, 1.8782e-01, -1.415e-01, 0.0, 0.0),
    3: (89.974, -1.5946e-01, 2.7404e-01, -1.9011e-01, -2.4774e-02, 2.552e-02, 0.0, 0.0),
    4: (-20.38, -1.5129e-01, 5.03e-01, -5.3516e-01, 2.7932e-01, -3.4423e-02, 0.0, 0.0),
    5: (-47.812, -7.5717e-04, 2.5584e-01, -3.0336e-01, 1.1715e-01, 8.4389e-02, 0.0, 0.0),
    6: (36.034, -2.0766e-01, -1.2692e-01, 6.1528e-01, -1.3369e+00, 1.4429e+00, -4.7633e-01, 0.0),
    7: (53.708, -2.1495e-01, 1.2685e-01, -2.8129e-01, 5.5123e-01, -5.1325e-01, 2.5566e-01, 0.0),
    8: (-86.375, 4.5197e-02, -1.5434e-01, 5.9273e-02, 2.9224e-03, -2.7028e-02, 9.9601e-03, 0.0),
    9: (-63.459, -3.0688e-02, 1.3038e-02, -5.1358e-02, 3.8419e-02, -1.5065e-02, 3.5363e-03, -3.8659e-04),
    10: (-14.849, -1.7798e-01, 6.2494e-02, -1.0083e-02, 1.5161e-03, -3.4749e-04, 5.2432e-05, -2.9969e-06),
    11: (-5.5715, -1.209e-01, 6.2092e-02, -2.6913e-02, 7.6184e-03, -1.3038e-03, 1.2102e-04, -4.6075e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874720B2/embodiment-6")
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
