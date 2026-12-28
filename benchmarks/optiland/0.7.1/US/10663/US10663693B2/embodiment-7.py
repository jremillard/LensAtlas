"""US10663693B2/embodiment-7: miniature camera lens, 7 elements, 4.31 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.31 / 1.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.592, None),  # 1: stop
    (1.847, 0.831, (1.545, 56.1)),
    (6.786, 0.03, None),
    (4.082, 0.23, (1.669, 19.5)),
    (2.826, 0.34, None),  # 5
    (7.274, 0.25, (1.669, 19.5)),
    (4.898, 0.017, None),
    (INF, 0.07, None),
    (8.256, 0.44, (1.544, 56)),
    (15.119, 0.162, None),  # 10
    (5.408, 0.3, (1.669, 19.5)),
    (5.159, 0.195, None),
    (393.802, 0.657, (1.544, 56)),
    (-1.339, 0.337, None),
    (-3.191, 0.414, (1.534, 55.9)),  # 15
    (1.829, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.14935, -1.7817e-03, 2.3574e-02, -4.892e-02, 6.3139e-02, -4.6358e-02, 1.8209e-02, -3.0183e-03, 0.0, 0.0),
    3: (20.39, -1.4039e-01, 2.442e-01, -2.8309e-01, 2.1219e-01, -1.0222e-01, 2.8885e-02, -3.8881e-03, 0.0, 0.0),
    4: (1.3722, -1.5496e-01, 2.3459e-01, -2.2548e-01, 1.349e-01, -4.0274e-02, 3.1236e-03, 9.2034e-04, 0.0, 0.0),
    5: (1.3753, -5.0609e-02, 2.5892e-02, 4.0905e-03, -2.3732e-02, 1.6663e-02, -2.0885e-03, 0.0, 0.0, 0.0),
    6: (-33.508, -3.3376e-02, -4.6054e-02, -8.0622e-04, 3.3668e-02, -1.0717e-01, 1.0179e-01, -3.135e-02, 0.0, 0.0),
    7: (-75.778, 1.4372e-02, -5.9892e-02, -2.3299e-02, 6.9945e-02, -1.2133e-01, 1.0493e-01, -3.0173e-02, 0.0, 0.0),
    9: (21.77, -8.1235e-02, 2.9326e-02, 6.6369e-03, -1.2281e-01, 1.2193e-01, -3.2115e-02, 0.0, 0.0, 0.0),
    10: (90.0, -9.6462e-02, -1.6117e-01, 5.2526e-01, -8.789e-01, 7.7216e-01, -3.4091e-01, 6.0425e-02, 0.0, 0.0),
    11: (11.329, -1.3074e-01, -2.1146e-01, 6.1539e-01, -8.3511e-01, 5.9086e-01, -2.0884e-01, 2.8903e-02, 0.0, 0.0),
    12: (-12.126, -8.9625e-02, -1.6041e-01, 3.2395e-01, -2.84e-01, 1.2917e-01, -2.8984e-02, 2.5198e-03, 0.0, 0.0),
    13: (90.0, -1.9886e-02, -3.5924e-02, -1.2466e-01, 2.6752e-01, -2.1949e-01, 9.005e-02, -1.8218e-02, 1.4443e-03, 0.0),
    14: (-6.1966, -1.0228e-01, 1.4623e-01, -1.9786e-01, 1.5123e-01, -6.2229e-02, 1.4211e-02, -1.7259e-03, 9.1171e-05, -6.6671e-07),
    15: (-3.343, -6.6243e-02, 4.8219e-03, -1.1653e-02, 1.7358e-02, -7.9611e-03, 1.8269e-03, -2.3231e-04, 1.5751e-05, -4.4714e-07),
    16: (-11.857, -6.793e-02, 2.6428e-02, -9.5791e-03, 2.5255e-03, -4.3794e-04, 4.4306e-05, -2.1167e-06, 1.2068e-08, 1.6632e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10663693B2/embodiment-7")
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
