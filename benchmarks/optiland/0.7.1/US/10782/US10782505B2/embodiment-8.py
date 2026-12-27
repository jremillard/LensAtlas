"""US10782505B2/embodiment-8: miniature camera lens, 6 elements, 8.26 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.26 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.804, None),  # 1: stop
    (2.558, 0.872, (1.535, 56.3)),
    (8.451, 0.06, None),
    (5.859, 0.631, (1.545, 56)),
    (-73.356, 0.425, None),  # 5
    (65.636, 0.23, (1.66, 20.4)),
    (3.548, 0.551, None),
    (9.955, 0.436, (1.566, 37.4)),
    (8.723, 1.456, None),
    (-14.791, 0.988, (1.656, 21.3)),  # 10
    (-4.023, 0.192, None),
    (-15.241, 0.522, (1.535, 56.3)),
    (3.986, 0.386, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 1.166, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.35419, 4.2367e-04, 9.2354e-04, -5.0282e-04, 2.0118e-04, -2.9038e-05, 0.0, 0.0),
    3: (-0.59585, -1.1273e-02, 7.3235e-03, -8.249e-05, -8.0372e-04, 1.2986e-04, 0.0, 0.0),
    4: (0.31116, -1.0883e-02, 4.8797e-03, 1.8155e-03, -1.3678e-03, 8.7937e-05, 2.3817e-05, 0.0),
    5: (-89.128, -3.0201e-03, -1.3205e-03, 5.399e-03, -3.241e-03, 6.8219e-04, -4.3841e-05, 0.0),
    6: (-61.72, -6.2709e-02, 9.0262e-02, -4.6184e-02, 1.1581e-02, -1.3712e-03, 6.0065e-05, 0.0),
    7: (-24.707, -8.0177e-03, 5.8143e-02, -1.3428e-02, -1.6591e-03, 9.6389e-04, 0.0, 0.0),
    8: (2.6611, -3.407e-02, 2.3703e-02, 1.3839e-02, -1.1259e-02, 2.9994e-03, -2.9602e-04, 0.0),
    9: (-24.606, -3.2438e-03, 1.0787e-02, 1.0748e-02, -7.4668e-03, 2.0665e-03, -2.3002e-04, 0.0),
    10: (-90.0, -6.9975e-03, -4.2729e-03, 6.4669e-04, 2.7213e-04, -1.7226e-04, 2.4069e-05, 0.0),
    11: (-1.8355, 6.7887e-03, -1.4718e-02, 6.4135e-03, -1.7072e-03, 2.9032e-04, -4.1662e-05, 3.7878e-06),
    12: (-8.0953, -7.212e-02, 1.9075e-02, -6.6528e-03, 3.2491e-03, -1.0511e-03, 1.6159e-04, -8.9504e-06),
    13: (-26.636, -4.6404e-02, 1.148e-02, -2.0682e-03, 2.3544e-04, -2.2507e-05, 1.8777e-06, -8.569e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782505B2/embodiment-8")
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
