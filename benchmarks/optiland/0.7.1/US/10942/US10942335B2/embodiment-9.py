"""US10942335B2/embodiment-9: wide-angle lens, 7 elements, 3.65 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.65 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.332, 0.442, (1.545, 56.1)),  # 1
    (3.799, 0.162, None),
    (INF, 0.172, None),  # 3: stop
    (187.97, 0.529, (1.544, 56)),
    (-2.769, -0.223, None),  # 5
    (INF, 0.25, None),
    (43.762, 0.221, (1.614, 26)),
    (4.582, 0.252, None),
    (-193.05, 0.505, (1.566, 37.4)),
    (6.757, 0.212, None),  # 10
    (-6.012, 1.158, (1.544, 56)),
    (-1.108, 0.02, None),
    (-2.694, 0.427, (1.642, 22.5)),
    (-4.762, 0.028, None),
    (1.174, 0.526, (1.534, 55.9)),  # 15
    (0.723, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.31843, 1.9982e-03, 2.4546e-02, -5.7898e-02, 6.6973e-02, -4.4761e-02, 1.179e-02, 0.0, 0.0, 0.0),
    2: (6.9553, -1.6527e-02, 2.5326e-02, -1.7217e-01, 3.2686e-01, -3.2004e-01, 1.2622e-01, 0.0, 0.0, 0.0),
    4: (-90.0, -5.8306e-02, 1.0424e-01, -4.3852e-01, 7.3119e-01, -6.8303e-01, 2.3799e-01, 0.0, 0.0, 0.0),
    5: (0.14339, -3.07e-02, -9.9281e-02, -6.6224e-02, 2.4334e-01, -2.3274e-01, 6.5514e-02, 0.0, 0.0, 0.0),
    7: (90.0, -2.7525e-02, -1.4074e-01, 1.2061e-01, -2.8589e-01, 4.2738e-01, -3.0758e-01, 7.8937e-02, 0.0, 0.0),
    8: (-13.126, -2.7124e-02, 5.6564e-02, -1.6593e-01, 1.9023e-01, -1.1196e-01, 3.3985e-02, -4.2697e-03, 0.0, 0.0),
    9: (90.0, -1.1633e-01, 9.1381e-02, -1.5712e-01, 1.8253e-01, -9.9406e-02, 2.5758e-02, -2.6087e-03, 0.0, 0.0),
    10: (2.9635, -8.7061e-02, 2.7136e-02, -5.3674e-03, 1.6735e-02, -1.873e-02, 6.3795e-03, -6.8026e-04, 0.0, 0.0),
    11: (1.4117, -4.6459e-02, -5.1613e-02, 9.9683e-02, 1.3455e-02, -8.1186e-02, 5.1943e-02, -1.5092e-02, 2.1437e-03, -1.2075e-04),
    12: (-1.8396, -3.4934e-02, 3.9664e-03, -2.7221e-03, -1.0063e-03, 4.6639e-03, -2.4497e-03, 5.5371e-04, -6.0068e-05, 2.5791e-06),
    13: (-15.437, 1.3694e-01, -5.2259e-02, 7.946e-03, 3.3908e-04, -4.007e-04, 7.8411e-05, -7.4656e-06, 3.5751e-07, -6.8791e-09),
    14: (-76.581, 1.7982e-01, -9.3937e-02, 2.7901e-02, -5.5669e-03, 7.4939e-04, -6.6285e-05, 3.6695e-06, -1.1485e-07, 1.5466e-09),
    15: (-1.0181, -1.7523e-01, 6.838e-02, -2.2039e-02, 4.4959e-03, -5.6229e-04, 4.3436e-05, -2.029e-06, 5.2676e-08, -5.8488e-10),
    16: (-2.6316, -6.461e-02, 2.7719e-02, -9.0503e-03, 1.8434e-03, -2.3413e-04, 1.8676e-05, -9.108e-07, 2.4804e-08, -2.8863e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10942335B2/embodiment-9")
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
