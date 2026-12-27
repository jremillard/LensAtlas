"""US11194128B2/embodiment-1: wide-angle lens, 7 elements, 3.48 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.48 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.078, 0.332, (1.576, 31)),  # 1
    (2.754, 0.191, None),
    (4.635, 0.328, (1.669, 19.4)),
    (5.891, 0.187, None),
    (INF, 0.068, None),  # 5: stop
    (100.0, 0.541, (1.544, 56)),
    (-2.277, -0.11, None),
    (INF, 0.14, None),
    (5.519, 0.3, (1.669, 19.4)),
    (3.278, 0.361, None),  # 10
    (-15.583, 0.34, (1.61, 26.7)),
    (12.68, 0.231, None),
    (-3.084, 1.363, (1.544, 56)),
    (-1.054, 0.03, None),
    (2.016, 0.724, (1.598, 28.2)),  # 15
    (0.932, 1.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.86147, 5.6821e-03, 6.775e-03, -3.5823e-02, 3.438e-02, -2.0485e-02, 4.4974e-03, 0.0, 0.0, 0.0),
    2: (0.8396, 1.0512e-03, -4.0137e-02, -9.4172e-03, -2.0074e-02, 2.4545e-02, -5.8126e-03, 0.0, 0.0, 0.0),
    3: (-39.68, -1.0114e-02, -6.7858e-02, -1.864e-02, 1.2124e-01, -9.2009e-02, 2.384e-02, 0.0, 0.0, 0.0),
    4: (34.448, -7.2657e-02, -5.8531e-02, 6.4072e-02, 1.7388e-02, -3.5973e-02, -7.8046e-03, 0.0, 0.0, 0.0),
    6: (-90.0, -2.2367e-02, -8.1844e-02, 6.9354e-02, -1.0923e-01, -1.8426e-02, 5.2832e-02, 0.0, 0.0, 0.0),
    7: (1.1463, -6.0048e-02, -1.8384e-02, 6.9063e-02, -2.4532e-01, 2.9414e-01, -1.5402e-01, 0.0, 0.0, 0.0),
    9: (-44.77, -8.6532e-02, -4.0018e-02, 5.8821e-02, -8.3668e-02, 7.193e-02, -2.6705e-02, 1.4652e-03, 0.0, 0.0),
    10: (-11.986, -2.5113e-02, -4.9065e-02, 6.5774e-02, -5.5472e-02, 3.0975e-02, -1.0314e-02, 1.453e-03, 0.0, 0.0),
    11: (87.231, -1.027e-01, 7.7323e-02, -1.3516e-01, 1.7585e-01, -1.1165e-01, 3.4028e-02, -4.0009e-03, 0.0, 0.0),
    12: (18.519, -8.1072e-02, 1.8472e-02, 8.3572e-03, -3.1338e-02, 1.9287e-02, -4.1614e-03, 2.6979e-04, 0.0, 0.0),
    13: (-2.5672, 4.7424e-02, -6.5526e-02, 8.2096e-02, -3.7496e-02, -3.0153e-02, 3.945e-02, -1.665e-02, 3.1894e-03, -2.3615e-04),
    14: (-3.6407, -1.4933e-01, 1.3354e-01, -1.1265e-01, 7.0976e-02, -2.8761e-02, 7.1325e-03, -1.0011e-03, 6.7522e-05, -1.3534e-06),
    15: (-0.83908, -8.6707e-02, 2.9705e-02, -8.4545e-03, 1.5015e-03, -1.514e-04, 5.3374e-06, 4.4738e-07, -4.9661e-08, 1.3536e-09),
    16: (-3.7776, -2.8934e-02, 1.138e-02, -3.3804e-03, 6.4987e-04, -8.2089e-05, 6.7687e-06, -3.515e-07, 1.0441e-08, -1.3508e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194128B2/embodiment-1")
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
