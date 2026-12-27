"""US9645359B2/embodiment-2: miniature camera lens, 6 elements, 2.047 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.047 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.97371, 0.203162, (1.565, 58)),  # 1
    (0.78784, 0.712226, None),
    (4.82706, 0.439626, (1.583, 30.2)),
    (-3.69268, 0.03092, None),
    (INF, 0.009165, None),  # 5: stop
    (-4.49611, 0.2, (1.65, 21.4)),
    (3.56082, 0.05073, None),
    (5.05777, 0.472544, (1.565, 58)),
    (-1.07606, 0.390595, None),
    (-11.2901, 0.388801, (1.565, 58)),  # 10
    (-2.41939, 1.120529, None),
    (-1.23331, 0.347001, (1.65, 21.4)),
    (-3.49542, 0.5, None),
    (INF, 0.2, None),
    (INF, 0.142261, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.947907, -3.23322e-02, 3.64212e-03, 2.83909e-03, 2.49633e-04, 1.16284e-14, -2.5343e-16),
    3: (-1.09595, -4.70699e-02, -4.11885e-02, -2.79695e-02, -7.51679e-02, -1.99934e-15, -6.54908e-17),
    4: (-34.68038, -2.77955e-02, -2.89444e-02, -7.28625e-03, 5.94054e-03, -1.93617e-15, -6.46706e-17),
    5: (-48.406542, 9.36098e-02, -1.01712e+00, 2.77923e+00, -3.23386e+00, -1.87736e-15, -6.45787e-17),
    6: (-0.386998, -1.68501e-02, -1.1835e+00, -1.2148e+00, 2.20353e+01, -1.87837e-15, -6.45787e-17),
    7: (-24.295455, -8.88002e-02, -1.39473e-01, 8.16944e-01, -2.49638e+00, -1.88284e-15, -6.45713e-17),
    8: (-51.0, -4.85617e-02, 2.46135e-01, -9.6862e-02, -1.59469e-01, -1.93821e-15, -6.45932e-17),
    9: (-0.942877, -1.8134e-02, -6.0384e-03, -1.93344e-01, 8.38336e-01, -1.97997e-15, -6.45632e-17),
    10: (-4.503023, -3.64127e-03, -2.47003e-05, 1.64565e-03, 2.37032e-03, -5.33884e-16, -5.73632e-17),
    11: (-1.071073, 9.42338e-03, 1.86442e-03, -1.38891e-04, -1.41133e-03, 5.37638e-15, -5.99639e-17),
    12: (-0.988344, -6.93004e-02, 1.14337e-02, -4.55471e-03, -2.39992e-03, -2.64404e-14, -1.50088e-16),
    13: (0.56709, -1.46364e-02, 5.09508e-04, 4.45135e-04, 1.12229e-04, 2.16158e-05, -1.87845e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9645359B2/embodiment-2")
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
